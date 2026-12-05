import pytest
from faq_agent import FAQAgent, IDK
from semantic import load_embedder


@pytest.fixture
def agent():
    embed = load_embedder()
    if not embed:
        pytest.skip("embedding model not available")
    return FAQAgent(embedder=embed)


def test_semantic_paraphrase(agent):
    assert agent.ask("Until what time does the library stay open?")["section"] == "Library timings"


def test_semantic_refusal(agent):
    assert agent.ask("What is the hostel fee?")["answer"] == IDK
