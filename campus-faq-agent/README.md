# Campus FAQ Agent v2
Students ask questions; answers are quoted from approved documents with document and section, or the agent says "I don't know".
**Built-in documents are fictional.** Not an official college tool.

## Roles
| Student portal (public) | Admin portal (login) |
|---|---|
| Chat, suggested questions, session chat history | Upload PDF/TXT/MD, view status, delete, restore samples |
| Source document, section and passage | 5-attempt lockout, 30-minute session, sign out |

## How retrieval works
1. Documents are split by Markdown heading, PDF page or text paragraphs (about 600 characters).
2. Meaning search: all-MiniLM-L6-v2 compares the question with each sentence (accept at similarity 0.6+).
3. Otherwise keyword search (BM25 + campus synonyms; accept at 60% weighted coverage).
4. Otherwise: "I don't know."
Answers are document text, never model-written.

Optional AI mode (needs `GEMINI_API_KEY`): retrieved passages go to Gemini, which picks a quote. Code shows it only if it is whole sentence(s) from the cited passage. This is the retrieval + generation (RAG) step. **Tested with simulated replies only.** A real quote can still be the wrong one.

## Run on Windows (PowerShell)
Python 3.12 recommended. In the project folder:

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-dev.txt
    Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
    .\.venv\Scripts\python.exe auth.py          # type a password, copy the printed hash
    notepad .streamlit\secrets.toml             # paste the hash, save
    .\.venv\Scripts\python.exe -m streamlit run app.py

Open http://localhost:8501. The first start downloads the embedding model (needs internet). The sidebar shows `meaning + keywords`; `keywords only` means the model did not load (see the terminal).

Environment variables also work instead of the secrets file:

    $env:ADMIN_USERNAME = "admin"
    $env:ADMIN_PASSWORD_HASH = 'paste-hash-in-single-quotes'

## Test

    .\.venv\Scripts\python.exe -m pytest -q
    .\.venv\Scripts\python.exe evaluate.py

Semantic tests are skipped if the model is unavailable.

## Verify by hand
| Check | Steps | Expect |
|---|---|---|
| Citation | Ask "What are the library timings?" | library.md, Library timings |
| Refusal | Ask "What is the hostel fee?" | I don't know |
| Student limits | Look at student page | No upload or delete controls |
| Wrong password | Admin login with wrong password | Error, no tools |
| Upload | Upload a .md containing `## Hostel fee` and `The hostel fee is Rs 40000 per year.` | Status Ready |
| Student sees it | Ask hostel fee again | Rs 40000 with citation |
| Delete | Tick Confirm, Delete, ask again | I don't know |
| PDF | Upload a text PDF | Cited by page |
| Scanned PDF | Upload an image-only PDF | Status Failed |

## Structure
    app.py            navigation
    views/            student.py, admin.py
    faq_agent.py      chunking, retrieval, answers, optional Gemini
    semantic.py       local embeddings
    store.py          uploads, processing, manifest
    auth.py           password hashing, lockout
    ui.py             shared styling
    evaluate.py       evaluation report generator
    data/             built-in sample documents
    tests/            tests and dev/heldout/fresh question sets
    docs/             report, analysis, write-up, demo, deployment
    .streamlit/       config.toml, secrets.toml.example
    storage/          created at runtime; not committed

## Responsible AI, privacy, limitations
- Verify important answers; citations are shown for that purpose.
- Chat history lives only in the browser session. Questions are not saved by the app; hosting logs are outside its control. AI mode sends question and passages to Google.
- Upload only approved documents with no personal data. Everything uploaded is readable by the public through answers.
- Similarity is not proof that a passage answers a question; wrong answers are possible.
- Many paraphrases are still refused (see evaluation).
- Single shared admin account. Lockout is global, so someone can temporarily block admin login. Not production-grade security.
- Streamlit Community Cloud storage is not permanent: uploads and hidden samples can reset. Put permanent documents in `data/` through Git, or add external storage.
- No OCR; English only.
