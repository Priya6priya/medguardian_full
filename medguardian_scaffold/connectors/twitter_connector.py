"""
Twitter/X connector (placeholder)
- Uses Bearer Token (Environment variable TWITTER_BEARER_TOKEN)
- Example function to search recent tweets using Twitter API v2 endpoints.
- NOTE: Twitter/X API and its endpoints and access levels change over time. Check latest docs and set proper auth.
"""
import os, requests, time
from typing import List, Dict, Optional

BEARER = os.getenv("TWITTER_BEARER_TOKEN", None)

SEARCH_URL = "https://api.twitter.com/2/tweets/search/recent"

def search_recent_tweets(query: str, max_results: int = 100, next_token: Optional[str] = None) -> Dict:
    if not BEARER:
        raise RuntimeError("TWITTER_BEARER_TOKEN not set in environment")
    headers = {"Authorization": f"Bearer {BEARER}"}
    params = {
        "query": query,
        "max_results": min(max_results,100),
        "tweet.fields": "created_at,geo,lang,author_id,text",
    }
    if next_token:
        params["next_token"] = next_token
    r = requests.get(SEARCH_URL, headers=headers, params=params, timeout=30)
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    print("This is a connector template. Set TWITTER_BEARER_TOKEN and call search_recent_tweets()")
