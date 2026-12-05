import pytest
from semantic import load_embedder


@pytest.fixture(autouse=True)
def keyword_mode(request, monkeypatch):
    """Most tests run without the model so they are fast and offline."""
    if "semantic" not in request.node.name:
        monkeypatch.setenv("FAQ_SEMANTIC", "0")
    load_embedder.cache_clear()
    yield
    load_embedder.cache_clear()
