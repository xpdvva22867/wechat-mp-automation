#!/usr/bin/env python3
"""WeChat Official Account draft API helper. AppSecret via Secure Vault surrogate."""
import json, sys, urllib.request, urllib.parse, mimetypes, uuid, os
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response, url_with_surrogate_query_param

APPID = "wxYOUR_APPID"
HOST = "api.weixin.qq.com"
CONN = "custom.wechat-mp"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")

def open_req(req):
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r:
        return read_json_response(r)

def get_token():
    url = url_with_surrogate_query_param(
        f"https://{HOST}/cgi-bin/token?grant_type=client_credential&appid={APPID}",
        CONN, allowed_hosts=[HOST])
    req = urllib.request.Request(url)
    data = open_req(req)
    if "access_token" not in data:
        print(json.dumps({"ok": False, "stage": "token", "resp": data}, ensure_ascii=False))
        sys.exit(1)
    return data["access_token"]

def post_json(path, token, payload):
    url = f"https://{HOST}{path}?access_token={urllib.parse.quote(token)}"
    req = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode(),
                                 headers={"Content-Type": "application/json"})
    return open_req(req)

def upload(path, token, filepath, field="media"):
    boundary = uuid.uuid4().hex
    ctype = mimetypes.guess_type(filepath)[0] or "image/jpeg"
    body = b""
    body += f"--{boundary}\r\n".encode()
    body += f'Content-Disposition: form-data; name="{field}"; filename="{os.path.basename(filepath)}"\r\n'.encode()
    body += f"Content-Type: {ctype}\r\n\r\n".encode()
    body += open(filepath, "rb").read() + b"\r\n"
    body += f"--{boundary}--\r\n".encode()
    url = f"https://{HOST}{path}?access_token={urllib.parse.quote(token)}"
    req = urllib.request.Request(url, data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
    return open_req(req)

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "token-test"
    token = get_token()
    if cmd == "token-test":
        print(json.dumps({"ok": True, "stage": "token", "token_len": len(token)}))
    elif cmd == "draft-count":
        print(json.dumps(post_json("/cgi-bin/draft/count", token, {}), ensure_ascii=False))
    elif cmd == "uploadimg":
        print(json.dumps(upload("/cgi-bin/media/uploadimg", token, sys.argv[2]), ensure_ascii=False))
    elif cmd == "add-material":
        print(json.dumps(upload("/cgi-bin/material/add_material?type=image", token, sys.argv[2]), ensure_ascii=False))
    elif cmd == "draft-add":
        payload = json.load(open(sys.argv[2], encoding="utf-8"))
        print(json.dumps(post_json("/cgi-bin/draft/add", token, payload), ensure_ascii=False))
    else:
        print("unknown cmd"); sys.exit(2)

if __name__ == "__main__":
    main()
