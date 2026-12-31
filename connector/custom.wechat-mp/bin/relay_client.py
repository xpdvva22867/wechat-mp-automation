#!/usr/bin/env python3
"""WeChat MP API via relay on user's server (fixed IP for whitelist).

Relay: POST https://your-server.example.com/wx-relay/api
Header X-Relay-Key from ~/workspace/wx-relay/shared_key
Actions: status, get_token, uploadimg, add_material, draft_add, draft_count
"""
import base64, json, os, sys, urllib.request

RELAY_URL = "https://your-server.example.com/wx-relay/api"
KEY_FILE = os.path.expanduser("~/workspace/wx-relay/shared_key")

def _key():
    return open(KEY_FILE).read().strip()

def call(payload):
    req = urllib.request.Request(
        RELAY_URL,
        data=json.dumps(payload, ensure_ascii=False).encode(),
        headers={"Content-Type": "application/json", "X-Relay-Key": _key()},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode())

def status():
    return call({"action": "status"})

def draft_count():
    return call({"action": "draft_count"})

def uploadimg(path):
    """Upload body image, return WeChat CDN url."""
    data = base64.b64encode(open(path, "rb").read()).decode()
    resp = call({"action": "uploadimg", "filename": os.path.basename(path),
                 "content_base64": data})
    if "url" not in resp:
        raise RuntimeError(f"uploadimg failed {path}: {resp}")
    return resp["url"]

def add_material(path):
    """Upload permanent image material (cover), return media_id."""
    data = base64.b64encode(open(path, "rb").read()).decode()
    resp = call({"action": "add_material", "filename": os.path.basename(path),
                 "content_base64": data, "type": "image"})
    if "media_id" not in resp:
        raise RuntimeError(f"add_material failed {path}: {resp}")
    return resp["media_id"]

def draft_add(articles):
    """articles: list of dicts (title/author/digest/content/thumb_media_id/...).
    Returns media_id of the draft (multi-article = merged group)."""
    resp = call({"action": "draft_add", "articles": articles})
    if "media_id" not in resp:
        raise RuntimeError(f"draft_add failed: {resp}")
    return resp["media_id"]

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "status":
        print(json.dumps(status(), ensure_ascii=False))
    elif cmd == "draft_count":
        print(json.dumps(draft_count(), ensure_ascii=False))
    else:
        print("usage: relay_client.py [status|draft_count]"); sys.exit(2)
