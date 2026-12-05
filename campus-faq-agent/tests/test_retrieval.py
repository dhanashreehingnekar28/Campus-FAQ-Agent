"""Retrieval and grounding tests for Campus FAQ Agent."""
from pathlib import Path
from faq_agent import FAQAgent, IDK, chunk_document
from semantic import load_embedder


def test_exact_question_retrieval():
    agent = FAQAgent(embedder=load_embedder())
    r = agent.ask("What is the minimum attendance required?")
    assert r["source"] == "attendance.md > Minimum attendance"
    assert r["verified"] is True
    assert "75%" in r["answer"]


def test_paraphrased_and_synonym_retrieval():
    agent = FAQAgent(embedder=load_embedder())
    r = agent.ask("What is the rechecking fee?")
    assert r["source"] == "examinations.md > Revaluation"
    assert r["verified"] is True


def test_irrelevant_question_refusal():
    agent = FAQAgent(embedder=load_embedder())
    for q in ["What is the capital of France?", "Who is the principal?", "What is the hostel fee?"]:
        r = agent.ask(q)
        assert r["answer"] == IDK
        assert r["source"] is None
        assert r["verified"] is False


def test_pdf_page_citation_preserved():
    sections = chunk_document("notice.pdf", [(1, "Exam form deadline is 15 March."), (2, "Hall tickets are issued 5 days before exams.")])
    agent = FAQAgent(sections=sections, embedder=load_embedder())
    r = agent.ask("When is the exam form deadline?")
    assert r["file"] == "notice.pdf"
    assert r["section"] == "Page 1"
    assert r["verified"] is True
