"""
Optional live YouTube lookup.  Set the environment variable YOUTUBE_API_KEY
(YouTube Data API v3) to enable the in-page 'Play here' button. Without a key
the app still works: every card opens a YouTube / Spotify search instead.
"""
import json
import os
import time
import urllib.parse
import urllib.request

_cache = {}
TTL = 6 * 3600


def enabled():
    return bool(os.environ.get("YOUTUBE_API_KEY"))


def search(query, n=4):
    key = os.environ.get("YOUTUBE_API_KEY")
    if not key:
        return []
    hit = _cache.get(query)
    if hit and time.time() - hit[0] < TTL:
        return hit[1]
    params = urllib.parse.urlencode(dict(part="snippet", q=query, type="video", maxResults=n,
                                         videoEmbeddable="true", safeSearch="strict", key=key))
    try:
        with urllib.request.urlopen("https://www.googleapis.com/youtube/v3/search?" + params, timeout=6) as r:
            data = json.load(r)
        items = [dict(id=i["id"]["videoId"], title=i["snippet"]["title"], channel=i["snippet"]["channelTitle"])
                 for i in data.get("items", [])]
    except Exception:
        return []
    _cache[query] = (time.time(), items)
    return items
