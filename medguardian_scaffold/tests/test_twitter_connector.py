import os
from connectors.twitter_connector import search_recent_tweets
import pytest
def test_twitter_connector_no_token(monkeypatch):
    monkeypatch.delenv("TWITTER_BEARER_TOKEN", raising=False)
    import pytest
    with pytest.raises(RuntimeError):
        search_recent_tweets("fever")
