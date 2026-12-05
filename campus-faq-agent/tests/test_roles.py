import os
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
import auth
from semantic import load_embedder

APP = str(Path(__file__).parent.parent / "app.py")


@pytest.fixture(autouse=True)
def env(tmp_path, monkeypatch):
    # Tests must ignore the developer's real .streamlit/secrets.toml.
    monkeypatch.setattr(auth, "setting", os.getenv)
    monkeypatch.setenv("FAQ_STORAGE_DIR", str(tmp_path))
    monkeypatch.setenv("FAQ_SEMANTIC", "0")
    load_embedder.cache_clear()
    monkeypatch.setenv("ADMIN_USERNAME", "admin")
    monkeypatch.setenv("ADMIN_PASSWORD_HASH", auth.hash_password("correct-horse-battery", 1000))
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    import streamlit as st
    st.cache_resource.clear()


def page_text(at):
    return " ".join(x.value for x in list(at.markdown) + list(at.caption)).replace("\\", "")


def test_student_chat_citation_refusal_history():
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.chat_input[0].set_value("What are the library timings?").run()
    at.chat_input[0].set_value("What is the hostel fee?").run()
    text = page_text(at)
    assert not at.exception and "Source document:** library.md" in text
    assert "I don't know" in text and len(at.chat_message) == 4


def test_suggested_question():
    at = AppTest.from_file(APP, default_timeout=30).run()
    next(b for b in at.button if b.label == "What are the library timings?").click().run()
    assert len(at.chat_message) == 2


def test_student_has_no_admin_controls():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.get("file_uploader")
    assert not [b for b in at.button if b.label in ("Delete", "Upload and process", "Sign out")]


def admin():
    at = AppTest.from_file(APP, default_timeout=30).run()
    return at.switch_page("views/admin.py").run()


def sign_in(at, password):
    at.text_input[0].set_value("admin")
    at.text_input[1].set_value(password)
    return next(b for b in at.button if b.label == "Sign in").click().run()


def test_admin_blocked_without_or_with_wrong_password():
    at = admin()
    assert not at.get("file_uploader") and not [b for b in at.button if b.label == "Delete"]
    at = sign_in(at, "wrong")
    assert at.error and not at.get("file_uploader")


def test_admin_login_delete_and_sign_out():
    at = sign_in(admin(), "correct-horse-battery")
    assert not at.exception and at.get("file_uploader")
    at.checkbox(key="confirmseed:library.md").check()
    at.button(key="deleteseed:library.md").click().run()
    assert not [b for b in at.button if b.key == "deleteseed:library.md"]
    next(b for b in at.button if b.label == "Sign out").click().run()
    assert not at.get("file_uploader")


def test_unconfigured_admin_fails_closed(monkeypatch):
    monkeypatch.delenv("ADMIN_PASSWORD_HASH")
    at = admin()
    assert at.warning and not at.text_input


def test_lockout():
    limiter = auth.Limiter()
    for _ in range(auth.MAX_ATTEMPTS):
        limiter.login("admin", "no", now=100)
    assert not limiter.login("admin", "correct-horse-battery", now=101)[0]
    assert limiter.login("admin", "correct-horse-battery", now=100 + auth.LOCK_SECONDS + 1)[0]