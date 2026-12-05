"""Document storage: validates uploads, extracts text, keeps a JSON manifest."""
import hashlib, io, json, os, re, threading, uuid
from datetime import datetime, timezone
from pathlib import Path
from faq_agent import FAQAgent, chunk_document
from semantic import load_embedder

ROOT = Path(__file__).parent
ALLOWED = {".pdf", ".txt", ".md"}
MAX_BYTES, MAX_PAGES, MAX_DOCS = 5 * 1024 * 1024, 100, 50
LOCK = threading.RLock()


class UploadError(ValueError):
    pass


def extract(name, data):
    if name.lower().endswith(".pdf"):
        from pypdf import PdfReader
        if not data.startswith(b"%PDF"):
            raise UploadError("Not a valid PDF file.")
        try:
            reader = PdfReader(io.BytesIO(data))
            if reader.is_encrypted:
                raise UploadError("Password-protected PDFs are not supported.")
            if len(reader.pages) > MAX_PAGES:
                raise UploadError(f"PDF has more than {MAX_PAGES} pages.")
            pages = [(n, p.extract_text() or "") for n, p in enumerate(reader.pages, 1)]
        except UploadError:
            raise
        except Exception:
            raise UploadError("The PDF could not be read.")
    else:
        try:
            pages = [(None, data.decode("utf-8-sig"))]
        except UnicodeDecodeError:
            raise UploadError("Text files must be UTF-8.")
        if "\x00" in pages[0][1]:
            raise UploadError("This does not look like a text file.")
    return pages


class Store:
    def __init__(self, folder=None, seed=ROOT / "data"):
        self.folder = Path(folder or os.getenv("FAQ_STORAGE_DIR") or ROOT / "storage")
        self.seed = Path(seed)
        self.manifest = self.folder / "manifest.json"

    def _read(self):
        if not self.manifest.exists():
            return {"docs": [], "hidden": []}
        return json.loads(self.manifest.read_text(encoding="utf-8"))

    def _write(self, m):
        self.folder.mkdir(parents=True, exist_ok=True)
        tmp = self.manifest.with_suffix(".tmp")
        tmp.write_text(json.dumps(m, indent=1), encoding="utf-8")
        os.replace(tmp, self.manifest)

    def add(self, filename, data):
        name = re.sub(r"[^A-Za-z0-9._ -]", "_", Path(filename.replace("\\", "/")).name).strip(" .")
        ext = Path(name).suffix.lower()
        if ext not in ALLOWED:
            raise UploadError("Only PDF, TXT and Markdown files are allowed.")
        if not data:
            raise UploadError("The file is empty.")
        if len(data) > MAX_BYTES:
            raise UploadError("File is larger than 5 MB.")
        digest = hashlib.sha256(data).hexdigest()
        with LOCK:
            m = self._read()
            if len(m["docs"]) >= MAX_DOCS:
                raise UploadError("Document limit reached. Delete outdated files first.")
            visible = [d for d in self.documents() if d["origin"] == "Uploaded" or d["status"] == "Ready"]
            if any(d["name"].lower() == name.lower() for d in visible):
                raise UploadError("A document with this name exists. Delete it first to replace it.")
            if any(d.get("sha256") == digest for d in m["docs"]):
                raise UploadError("This exact file is already uploaded.")
            doc = {"id": uuid.uuid4().hex, "name": name, "sha256": digest, "size": len(data), "origin": "Uploaded",
                   "uploaded": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}
            try:
                sections = chunk_document(name, extract(name, data))
                if not sections:
                    raise UploadError("No readable text found (scanned PDFs need OCR first).")
                doc.update(status="Ready", approved=False, error="", sections=sections)
            except UploadError as e:
                doc.update(status="Failed", approved=False, error=str(e), sections=[])
            m["docs"].append(doc)
            self._write(m)
        return doc

    def documents(self):
        m = self._read()
        out = []
        for path in sorted(self.seed.glob("*.md")):
            if path.name not in m["hidden"]:
                out.append({"id": "seed:" + path.name, "name": path.name, "origin": "Built-in", "status": "Ready",
                            "approved": True, "error": "", "size": path.stat().st_size, "uploaded": "In repository",
                            "sections": chunk_document(path.name, [(None, path.read_text(encoding="utf-8"))])})
        return out + m["docs"]

    def delete(self, doc_id):
        with LOCK:
            m = self._read()
            if doc_id.startswith("seed:"):
                m["hidden"] = sorted(set(m["hidden"]) | {doc_id[5:]})
            else:
                m["docs"] = [d for d in m["docs"] if d["id"] != doc_id]
            self._write(m)

    def restore_builtin(self):
        with LOCK:
            m = self._read()
            uploaded = {d["name"].lower() for d in m["docs"]}
            m["hidden"] = [n for n in m["hidden"] if n.lower() in uploaded]
            self._write(m)

    def set_approved(self, doc_id, approved):
        with LOCK:
            m = self._read()
            for d in m["docs"]:
                if d["id"] == doc_id and d["status"] == "Ready":
                    d["approved"] = bool(approved)
            self._write(m)

    def agent(self):
        """Fresh index from the current approved & ready documents, so changes reach students immediately."""
        with LOCK:
            return FAQAgent(embedder=load_embedder(),
                            sections=[s for d in self.documents()
                                      if d["status"] == "Ready" and d.get("approved", True)
                                      for s in d["sections"]])
