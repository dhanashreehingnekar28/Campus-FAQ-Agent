import io
import pytest
from faq_agent import IDK
from store import Store, UploadError, MAX_BYTES

HOSTEL = b"# Hostel\n## Hostel fee\nThe hostel fee is Rs 40000 per year."


@pytest.fixture
def store(tmp_path):
    return Store(tmp_path)


def pdf(text=""):
    from reportlab.pdfgen import canvas
    buf = io.BytesIO()
    c = canvas.Canvas(buf)
    if text:
        c.drawString(72, 720, text)
    c.showPage(); c.save()
    return buf.getvalue()


def test_upload_reaches_students_and_delete_removes(store):
    assert store.agent().ask("What is the hostel fee?")["answer"] == IDK
    d = store.add("hostel.md", HOSTEL)
    store.set_approved(d["id"], True)
    r = Store(store.folder).agent().ask("What is the hostel fee?")
    assert d["status"] == "Ready" and r["source"] == "hostel.md > Hostel fee" and "40000" in r["answer"]
    store.delete(d["id"])
    assert store.agent().ask("What is the hostel fee?")["answer"] == IDK


def test_txt_upload(store):
    d = store.add("canteen.txt", b"The canteen serves lunch from 12 PM to 2 PM.")
    store.set_approved(d["id"], True)
    assert store.agent().ask("When does the canteen serve lunch?")["file"] == "canteen.txt"


def test_pdf_upload_cites_page(store):
    d = store.add("bus.pdf", pdf("The campus bus leaves Sion station at 8 AM."))
    store.set_approved(d["id"], True)
    r = store.agent().ask("When does the campus bus leave Sion station?")
    assert r["source"] == "bus.pdf > Page 1"


@pytest.mark.parametrize("name,data", [("empty.pdf", pdf()), ("bad.pdf", b"hello"), ("bin.txt", b"\xff\xfe\x00")])
def test_unreadable_files_marked_failed(store, name, data):
    d = store.add(name, data)
    assert d["status"] == "Failed" and d["error"] and not d["sections"]


@pytest.mark.parametrize("name,data", [("x.exe", b"a"), ("e.txt", b""), ("big.txt", b"a" * (MAX_BYTES + 1)),
                                       ("library.md", b"## x\ny")])
def test_rejected_uploads(store, name, data):
    with pytest.raises(UploadError):
        store.add(name, data)


def test_duplicate_and_path_traversal(store):
    d = store.add("../../evil.md", HOSTEL)
    assert d["name"] == "evil.md"
    with pytest.raises(UploadError):
        store.add("copy.md", HOSTEL)


def test_builtin_delete_and_restore(store):
    store.delete("seed:library.md")
    assert store.agent().ask("What are the library timings?")["answer"] == IDK
    store.restore_builtin()
    assert store.agent().ask("What are the library timings?")["file"] == "library.md"
