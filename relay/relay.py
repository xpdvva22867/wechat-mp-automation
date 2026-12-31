#!/usr/bin/env python3
"""WeChat Official Account API relay + admin panel.

Runs on a small self-owned server behind nginx:
  /                     admin panel (username/password login)
  /setup-admin/<token>  one-time page to create the admin account
  /wx-relay/api         API relay for Muse (X-Relay-Key auth)
  /wx-relay/setup/<t>   one-time AppSecret setup page

The AppSecret lives only in a local 600-permission file on the server.
The access_token is cached in memory and never returned to callers.
"""
import base64
import hashlib
import hmac
import html
import json
import mimetypes
import os
import secrets
import time
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BEIJING = timezone(timedelta(hours=8), "Asia/Shanghai")


def beijing_now_text():
    return datetime.now(BEIJING).strftime("%Y-%m-%d %H:%M:%S")

APPID = "wxYOUR_APPID"
EGRESS_IP = "YOUR_SERVER_IP"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SECRET_FILE = os.path.join(BASE_DIR, "appsecret")
SHARED_KEY_FILE = os.path.join(BASE_DIR, "shared_key")
SETUP_TOKEN_FILE = os.path.join(BASE_DIR, "setup_token")
ADMIN_FILE = os.path.join(BASE_DIR, "admin.json")
ADMIN_SETUP_TOKEN_FILE = os.path.join(BASE_DIR, "admin_setup_token")
LOG_FILE = os.path.join(BASE_DIR, "relay.log")
WX_API = "https://api.weixin.qq.com/cgi-bin"
MAX_BODY = 32 * 1024 * 1024
START_TIME = time.time()

_token = {"value": None, "expires_at": 0.0}
_sessions = {}          # session token -> expiry timestamp
_login_fails = {}       # ip -> [count, locked_until]


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return ""


def write_secret_file(path, value):
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, value.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o600)


def log_event(message):
    try:
        if os.path.exists(LOG_FILE) and os.path.getsize(LOG_FILE) > 512 * 1024:
            with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as f:
                tail = f.readlines()[-500:]
            with open(LOG_FILE, "w", encoding="utf-8") as f:
                f.writelines(tail)
        stamp = beijing_now_text()
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{stamp}] {message}\n")
    except OSError:
        pass


# ---------- WeChat API ----------

def http_json(url, payload=None, timeout=30):
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = "application/json; charset=utf-8"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def http_multipart(url, filename, content, extra_fields=None, timeout=60):
    boundary = "----wxrelay" + uuid.uuid4().hex
    mime = mimetypes.guess_type(filename)[0] or "application/octet-stream"
    parts = []
    for name, value in (extra_fields or {}).items():
        parts.append(
            f'--{boundary}\r\nContent-Disposition: form-data; name="{name}"\r\n\r\n{value}\r\n'.encode("utf-8")
        )
    parts.append(
        (
            f'--{boundary}\r\nContent-Disposition: form-data; name="media"; '
            f'filename="{filename}"\r\nContent-Type: {mime}\r\n\r\n'
        ).encode("utf-8")
        + content
        + b"\r\n"
    )
    parts.append(f"--{boundary}--\r\n".encode("utf-8"))
    body = b"".join(parts)
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


class NotConfigured(Exception):
    pass


def get_token(force=False):
    now = time.time()
    if not force and _token["value"] and _token["expires_at"] - now > 300:
        return _token["value"], int(_token["expires_at"] - now), True
    secret = read_file(SECRET_FILE)
    if not secret:
        raise NotConfigured()
    qs = urllib.parse.urlencode(
        {"grant_type": "client_credential", "appid": APPID, "secret": secret}
    )
    result = http_json(f"{WX_API}/token?{qs}")
    if "access_token" not in result:
        log_event(f"token 获取失败 errcode={result.get('errcode')} {result.get('errmsg', '')}")
        raise RuntimeError(json.dumps(result, ensure_ascii=False))
    _token["value"] = result["access_token"]
    _token["expires_at"] = now + int(result.get("expires_in", 7200))
    log_event("token 已刷新")
    return _token["value"], int(result.get("expires_in", 7200)), False


def call_wx(build_request):
    token, _, _ = get_token()
    result = build_request(token)
    if isinstance(result, dict) and result.get("errcode") in (40001, 40014, 42001):
        token, _, _ = get_token(force=True)
        result = build_request(token)
    return result


# ---------- DataCube statistics ----------

DATACUBE_APIS = {
    "getusersummary", "getusercumulate", "getarticlesummary", "getarticletotal",
    "getarticleread", "getarticleshare", "getbizsummary", "getarticletotaldetail",
    "getuserread", "getusershare",
}
_stats_cache = {}


def call_datacube(api_name, begin_date, end_date):
    if api_name not in DATACUBE_APIS:
        return {"errcode": -1, "errmsg": f"datacube api not allowed: {api_name}"}
    return call_wx(lambda t: http_json(
        f"https://api.weixin.qq.com/datacube/{api_name}?access_token={t}",
        {"begin_date": begin_date, "end_date": end_date}))


def _date_range(days):
    end = datetime.now(BEIJING).date() - timedelta(days=1)
    begin = end - timedelta(days=days - 1)
    return begin, end


def _chunks(begin, end, size):
    cur = begin
    while cur <= end:
        chunk_end = min(cur + timedelta(days=size - 1), end)
        yield cur, chunk_end
        cur = chunk_end + timedelta(days=1)


def collect_stats(days=7, force=False):
    days = max(1, min(int(days), 30))
    cached = _stats_cache.get(days)
    if not force and cached and time.time() - cached[0] < 600:
        return cached[1]
    begin, end = _date_range(days)
    fmt = "%Y-%m-%d"
    errors = []
    daily = {}
    for offset in range(days):
        d = (begin + timedelta(days=offset)).strftime(fmt)
        daily[d] = {"date": d, "new_user": 0, "cancel_user": 0,
                    "read_count": 0, "share_count": 0, "fav_count": 0}

    def note_error(api_name, result):
        if isinstance(result, dict) and result.get("errcode"):
            errors.append({"api": api_name, "errcode": result.get("errcode"),
                           "errmsg": result.get("errmsg", "")})
            return True
        return False

    # User growth / cumulative: max 7-day spans.
    cumulate_user = None
    user_data_ok = False
    article_data_ok = False
    for b, e in _chunks(begin, end, 7):
        r = call_datacube("getusersummary", b.strftime(fmt), e.strftime(fmt))
        if not note_error("getusersummary", r):
            user_data_ok = True
            for item in r.get("list", []):
                d = daily.get(item.get("ref_date"))
                if d:
                    d["new_user"] += int(item.get("new_user", 0) or 0)
                    d["cancel_user"] += int(item.get("cancel_user", 0) or 0)
        r = call_datacube("getusercumulate", b.strftime(fmt), e.strftime(fmt))
        if not note_error("getusercumulate", r):
            for item in r.get("list", []):
                if item.get("cumulate_user") is not None:
                    cumulate_user = int(item["cumulate_user"])

    # Article daily data: 1-day spans only.
    articles = {}
    for b, e in _chunks(begin, end, 1):
        r = call_datacube("getarticlesummary", b.strftime(fmt), e.strftime(fmt))
        if note_error("getarticlesummary", r):
            if errors and errors[-1]["errcode"] in (48001, 50002):
                break  # no permission: don't hammer the API per day
            continue
        article_data_ok = True
        d = daily[b.strftime(fmt)]
        for item in r.get("list", []):
            read = int(item.get("int_page_read_count", 0) or 0)
            share = int(item.get("share_count", 0) or 0)
            fav = int(item.get("add_to_fav_count", 0) or 0)
            d["read_count"] += read
            d["share_count"] += share
            d["fav_count"] += fav
            title = item.get("title") or "(无标题)"
            a = articles.setdefault(title, {"title": title, "read_count": 0,
                                            "share_count": 0, "fav_count": 0})
            a["read_count"] += read
            a["share_count"] += share
            a["fav_count"] += fav

    # Probe newer interfaces once (yesterday) so the panel can report status.
    probe = {}
    for api_name in ("getbizsummary", "getarticletotaldetail", "getarticletotal"):
        r = call_datacube(api_name, end.strftime(fmt), end.strftime(fmt))
        if isinstance(r, dict) and r.get("errcode"):
            probe[api_name] = {"ok": False, "errcode": r.get("errcode"),
                               "errmsg": r.get("errmsg", "")}
        else:
            probe[api_name] = {"ok": True,
                               "items": len(r.get("list", [])) if isinstance(r, dict) else 0}

    rows = [daily[d] for d in sorted(daily)]
    # No permission / no data must read as "—", never as fake zeros.
    for row in rows:
        if not user_data_ok:
            row["new_user"] = row["cancel_user"] = None
        if not article_data_ok:
            row["read_count"] = row["share_count"] = row["fav_count"] = None
    yesterday = rows[-1] if rows else {}
    result = {
        "ok": True,
        "days": days,
        "begin_date": begin.strftime(fmt),
        "end_date": end.strftime(fmt),
        "cumulate_user": cumulate_user,
        "yesterday": yesterday,
        "daily": rows,
        "articles": sorted(articles.values(),
                           key=lambda a: a["read_count"], reverse=True)[:20],
        "errors": errors,
        "probe": probe,
        "fetched_at": beijing_now_text(),
    }
    _stats_cache[days] = (time.time(), result)
    return result


# ---------- Admin auth ----------

def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt), 200_000
    ).hex()
    return salt, digest


def load_admin():
    raw = read_file(ADMIN_FILE)
    if not raw:
        return None
    try:
        return json.loads(raw)
    except ValueError:
        return None


def save_admin(username, password):
    salt, digest = hash_password(password)
    write_secret_file(ADMIN_FILE, json.dumps(
        {"username": username, "salt": salt, "hash": digest}, ensure_ascii=False))


def check_password(admin, password):
    _, digest = hash_password(password, admin["salt"])
    return hmac.compare_digest(digest, admin["hash"])


def new_session():
    token = secrets.token_urlsafe(32)
    _sessions[token] = time.time() + 7 * 24 * 3600
    return token


# ---------- Pages ----------

CSS = """
*{box-sizing:border-box}body{font-family:system-ui,-apple-system,sans-serif;background:#0b1220;
color:#e2e8f0;margin:0;min-height:100vh}
.wrap{max-width:880px;margin:0 auto;padding:24px 16px 48px}
.card{background:#131c2e;border:1px solid #1e293b;border-radius:16px;padding:24px;margin-bottom:16px}
.login{max-width:400px;margin:12vh auto 0}
h1{font-size:22px;margin:0 0 4px}h2{font-size:16px;margin:0 0 14px}
.sub{color:#94a3b8;font-size:14px;margin:0 0 16px;line-height:1.6}
input{width:100%;padding:12px;border-radius:10px;border:1px solid #334155;background:#0b1220;
color:#e2e8f0;font-size:16px;margin:6px 0 14px}
button{padding:11px 18px;border:0;border-radius:10px;background:#07c160;color:#fff;
font-size:15px;cursor:pointer}
button.ghost{background:#1e293b;color:#cbd5e1}button.danger{background:#b91c1c}
button:active{opacity:.8}.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}
.stat{background:#0b1220;border:1px solid #1e293b;border-radius:12px;padding:16px}
.stat .k{color:#94a3b8;font-size:13px}.stat .v{font-size:20px;font-weight:600;margin-top:6px;word-break:break-all}
.ok{color:#4ade80}.bad{color:#f87171}.warn{color:#fbbf24}
code{background:#0b1220;border:1px solid #1e293b;border-radius:6px;padding:2px 7px;word-break:break-all}
pre{background:#0b1220;border:1px solid #1e293b;border-radius:12px;padding:14px;overflow:auto;
font-size:12.5px;line-height:1.7;max-height:320px;white-space:pre-wrap;word-break:break-all}
.msg{padding:12px 14px;border-radius:10px;margin-bottom:14px;font-size:14px;display:none}
.msg.err{background:#450a0a;color:#fca5a5;display:block}
.msg.good{background:#052e16;color:#86efac;display:block}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;gap:10px}
label{font-size:14px;color:#cbd5e1}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:8px 6px;text-align:right;border-bottom:1px solid #1e293b;white-space:nowrap}
th{color:#94a3b8;font-weight:500}td:first-child,th:first-child{text-align:left}
.tblwrap{overflow-x:auto}
"""

JS = """
async function api(path, body){
  const r = await fetch(path,{method: body===undefined?'GET':'POST',
    headers:{'Content-Type':'application/json','X-Admin':'1'},
    body: body===undefined?undefined:JSON.stringify(body)});
  return {status:r.status, data: await r.json().catch(()=>({}))};
}
function show(id,text,good){const el=document.getElementById(id);el.textContent=text;
  el.className='msg '+(good?'good':'err');}
async function refreshStatus(){
  const {data}=await api('/admin/api/status');
  document.getElementById('st-configured').innerHTML=data.configured
    ?'<span class="ok">已配置</span>':'<span class="bad">未配置</span>';
  document.getElementById('st-token').textContent=data.token_cached
    ?('已缓存，剩 '+Math.floor(data.token_expires_in/60)+' 分钟'):'未缓存';
  document.getElementById('st-uptime').textContent=data.uptime_text;
  document.getElementById('st-time').textContent=data.server_time;
}
async function draftCount(){
  const el=document.getElementById('st-drafts');el.textContent='查询中…';
  const {data}=await api('/admin/api/draft_count',{});
  el.textContent=(data.total_count!==undefined)?data.total_count+' 篇'
    :('失败 '+(data.errmsg||data.error||''));
  loadLogs();
}
async function refreshToken(){
  const {data}=await api('/admin/api/refresh_token',{});
  show('msg',data.ok?('token 已刷新，有效期 '+Math.floor(data.expires_in/60)+' 分钟')
    :('刷新失败：'+(data.errmsg||data.error||'')),data.ok);
  refreshStatus();loadLogs();
}
async function loadLogs(){
  const {data}=await api('/admin/api/logs');
  document.getElementById('logs').textContent=(data.lines||[]).join('\\n')||'（暂无日志）';
}
async function revealKey(){
  const {data}=await api('/admin/api/shared_key');
  document.getElementById('shared-key').textContent=data.shared_key||'';
}
async function rotateKey(){
  if(!confirm('轮换后旧密钥立即失效，Muse 那边要同步更新新密钥。确定轮换？'))return;
  const {data}=await api('/admin/api/rotate_shared_key',{});
  if(data.shared_key){document.getElementById('shared-key').textContent=data.shared_key;
    show('msg','新密钥已生成，记得告诉 Muse 更新配置',true);}
  loadLogs();
}
async function setSecret(ev){ev.preventDefault();
  const v=document.getElementById('new-secret').value.trim();if(!v)return;
  const {data}=await api('/admin/api/set_secret',{secret:v});
  show('msg',data.ok?'AppSecret 已更新':('失败：'+(data.error||'')),data.ok);
  document.getElementById('new-secret').value='';refreshStatus();loadLogs();}
async function changePassword(ev){ev.preventDefault();
  const cur=document.getElementById('cur-pw').value;
  const nw=document.getElementById('new-pw').value;
  const {data}=await api('/admin/api/change_password',{current:cur,new:nw});
  show('msg',data.ok?'密码已修改':('失败：'+(data.error||'')),data.ok);
  document.getElementById('cur-pw').value='';document.getElementById('new-pw').value='';}
refreshStatus();loadLogs();
"""


def page(title, body):
    return (f"<!DOCTYPE html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">"
            f"<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head>"
            f"<body>{body}</body></html>")


def login_page(error=""):
    msg = f'<div class="msg err">{html.escape(error)}</div>' if error else ""
    return page("登录 · 微信 API 中转后台", f"""
<div class="wrap"><div class="card login">
<h1>微信 API 中转后台</h1><p class="sub">「你的公众号」公众号 API 中转管理</p>
{msg}
<form method="post" action="/login">
<label>用户名</label><input name="username" autocomplete="username" required>
<label>密码</label><input name="password" type="password" autocomplete="current-password" required>
<button type="submit" style="width:100%">登录</button></form>
</div></div>""")


def setup_admin_page(error=""):
    msg = f'<div class="msg err">{html.escape(error)}</div>' if error else ""
    return page("创建管理员账号", f"""
<div class="wrap"><div class="card login">
<h1>创建管理员账号</h1>
<p class="sub">给这个管理后台设置用户名和密码。密码只以哈希形式保存在服务器本地，
保存后这个链接立即失效。</p>
{msg}
<form method="post">
<label>用户名</label><input name="username" autocomplete="username" required>
<label>密码（至少 8 位）</label><input name="password" type="password" autocomplete="new-password" required>
<label>再输一次密码</label><input name="password2" type="password" autocomplete="new-password" required>
<button type="submit" style="width:100%">创建并登录</button></form>
</div></div>""")


def dashboard_page(username):
    return page("微信 API 中转后台", f"""
<div class="wrap">
<div class="top"><div><h1>微信 API 中转后台</h1>
<p class="sub" style="margin:0">「你的公众号」· AppID <code>{APPID}</code> · 出口 IP <code>{EGRESS_IP}</code></p></div>
<form method="post" action="/logout"><button class="ghost" type="submit">退出（{html.escape(username)}）</button></form></div>
<div id="msg" class="msg"></div>
<div class="card"><h2>最近调用日志</h2><pre id="logs">加载中…</pre>
<button class="ghost" onclick="loadLogs()">刷新日志</button></div>
<div class="card"><h2>运行状态</h2><div class="grid">
<div class="stat"><div class="k">AppSecret</div><div class="v" id="st-configured">…</div></div>
<div class="stat"><div class="k">access_token</div><div class="v" id="st-token" style="font-size:16px">…</div></div>
<div class="stat"><div class="k">草稿箱</div><div class="v" id="st-drafts">未查询</div></div>
<div class="stat"><div class="k">服务已运行</div><div class="v" id="st-uptime" style="font-size:16px">…</div></div>
<div class="stat"><div class="k">北京时间</div><div class="v" id="st-time" style="font-size:16px">…</div></div>
</div>
<div class="row" style="margin-top:16px">
<button onclick="draftCount()">查询草稿数</button>
<button class="ghost" onclick="refreshToken()">刷新 token</button>
<button class="ghost" onclick="refreshStatus()">刷新状态</button>
</div></div>
<div class="card"><h2>中转接口</h2>
<p class="sub">端点 <code>POST https://your-server.example.com/wx-relay/api</code>，
请求头 <code>X-Relay-Key</code> 鉴权。支持 status / get_token / uploadimg /
add_material / draft_add / draft_count。</p>
<p class="sub">共享密钥：<code id="shared-key">••••••••</code></p>
<div class="row"><button class="ghost" onclick="revealKey()">显示密钥</button>
<button class="danger" onclick="rotateKey()">轮换密钥</button></div></div>
<div class="card"><h2>更新 AppSecret</h2>
<form onsubmit="setSecret(event)">
<input id="new-secret" type="password" autocomplete="off" placeholder="新的 AppSecret">
<button type="submit">保存</button></form></div>
<div class="card"><h2>修改登录密码</h2>
<form onsubmit="changePassword(event)">
<input id="cur-pw" type="password" autocomplete="current-password" placeholder="当前密码">
<input id="new-pw" type="password" autocomplete="new-password" placeholder="新密码（至少 8 位）">
<button type="submit">修改密码</button></form></div>
</div><script>{JS}</script>""")


SETUP_SECRET_PAGE = page("设置公众号 AppSecret", """
<div class="wrap"><div class="card login"><h1>设置公众号 AppSecret</h1>
<p class="sub">填入「你的公众号」的 AppSecret。它只保存在这台服务器本地（权限 600），
保存后这个链接立即失效。</p>
<form method="post"><label>AppSecret</label>
<input name="secret" type="password" autocomplete="off" required>
<button type="submit" style="width:100%">保存</button></form></div></div>""")

DONE_PAGE = page("已保存", """
<div class="wrap"><div class="card login" style="text-align:center"><h1>✅ 已保存</h1>
<p class="sub">设置链接已失效。回到聊天里告诉 Muse「填好了」。</p></div></div>""")


# ---------- HTTP handler ----------

class Handler(BaseHTTPRequestHandler):
    server_version = "wx-relay"

    def log_message(self, fmt, *args):
        pass  # never log paths (tokens live in URLs)

    def send_body(self, code, body, content_type="application/json; charset=utf-8",
                  extra_headers=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False)
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra_headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(data)

    def redirect(self, location, extra_headers=None):
        headers = {"Location": location}
        headers.update(extra_headers or {})
        self.send_body(303, "", "text/plain", headers)

    def read_body(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_BODY:
            raise ValueError("body too large")
        return self.rfile.read(length) if length else b""

    def read_form(self):
        return {k: v[0] for k, v in
                urllib.parse.parse_qs(self.read_body().decode("utf-8")).items()}

    def client_ip(self):
        return self.headers.get("X-Real-IP") or self.client_address[0]

    def session_user(self):
        cookie = self.headers.get("Cookie", "")
        for part in cookie.split(";"):
            name, _, value = part.strip().partition("=")
            if name == "wx_admin" and value in _sessions:
                if _sessions[value] > time.time():
                    admin = load_admin()
                    return admin["username"] if admin else None
                del _sessions[value]
        return None

    def set_session_cookie(self):
        token = new_session()
        return {"Set-Cookie":
                f"wx_admin={token}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=604800"}

    # ----- admin pages -----
    def handle_root(self):
        if not load_admin():
            self.send_body(200, page("微信 API 中转后台", """
<div class="wrap"><div class="card login" style="text-align:center">
<h1>微信 API 中转后台</h1><p class="sub">管理员账号还没创建，
请用 Muse 给你的一次性链接创建。</p></div></div>"""), "text/html; charset=utf-8")
            return
        user = self.session_user()
        if user:
            self.send_body(200, dashboard_page(user), "text/html; charset=utf-8")
        else:
            self.send_body(200, login_page(), "text/html; charset=utf-8")

    def handle_setup_admin(self, token, method):
        expected = read_file(ADMIN_SETUP_TOKEN_FILE)
        if load_admin() or not expected or not hmac.compare_digest(token, expected):
            self.send_body(404, {"ok": False, "error": "setup link invalid or already used"})
            return
        if method == "GET":
            self.send_body(200, setup_admin_page(), "text/html; charset=utf-8")
            return
        form = self.read_form()
        username = form.get("username", "").strip()
        password = form.get("password", "")
        if not (2 <= len(username) <= 32):
            self.send_body(400, setup_admin_page("用户名长度要在 2–32 个字符之间"),
                           "text/html; charset=utf-8")
            return
        if len(password) < 8:
            self.send_body(400, setup_admin_page("密码至少 8 位"), "text/html; charset=utf-8")
            return
        if password != form.get("password2", ""):
            self.send_body(400, setup_admin_page("两次输入的密码不一致"),
                           "text/html; charset=utf-8")
            return
        save_admin(username, password)
        try:
            os.remove(ADMIN_SETUP_TOKEN_FILE)
        except OSError:
            pass
        log_event(f"管理员账号已创建：{username}")
        self.redirect("/", self.set_session_cookie())

    def handle_login(self):
        ip = self.client_ip()
        count, locked_until = _login_fails.get(ip, [0, 0])
        if locked_until > time.time():
            self.send_body(429, login_page("尝试次数太多，请 5 分钟后再试"),
                           "text/html; charset=utf-8")
            return
        form = self.read_form()
        admin = load_admin()
        if (admin and form.get("username", "") == admin["username"]
                and check_password(admin, form.get("password", ""))):
            _login_fails.pop(ip, None)
            log_event(f"管理员登录成功（{ip}）")
            self.redirect("/", self.set_session_cookie())
        else:
            count += 1
            if count >= 5:
                _login_fails[ip] = [0, time.time() + 300]
            else:
                _login_fails[ip] = [count, 0]
            log_event(f"管理员登录失败（{ip}，第 {count} 次）")
            time.sleep(1)
            self.send_body(401, login_page("用户名或密码不对"), "text/html; charset=utf-8")

    def handle_logout(self):
        cookie = self.headers.get("Cookie", "")
        for part in cookie.split(";"):
            name, _, value = part.strip().partition("=")
            if name == "wx_admin":
                _sessions.pop(value, None)
        self.redirect("/", {"Set-Cookie": "wx_admin=; Path=/; HttpOnly; Secure; Max-Age=0"})

    def handle_admin_api(self, path, method):
        if not self.session_user():
            self.send_body(401, {"ok": False, "error": "unauthorized"})
            return
        if method == "POST" and self.headers.get("X-Admin") != "1":
            self.send_body(403, {"ok": False, "error": "forbidden"})
            return
        try:
            if path == "/admin/api/status":
                up = int(time.time() - START_TIME)
                self.send_body(200, {
                    "ok": True,
                    "configured": bool(read_file(SECRET_FILE)),
                    "appid": APPID,
                    "egress_ip": EGRESS_IP,
                    "token_cached": bool(_token["value"]),
                    "token_expires_in": max(0, int(_token["expires_at"] - time.time())),
                    "uptime_text": f"{up // 3600} 小时 {up % 3600 // 60} 分钟",
                    "server_time": beijing_now_text(),
                })
            elif path == "/admin/api/stats":
                qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
                days = int((qs.get("days") or ["7"])[0])
                force = (qs.get("force") or ["0"])[0] == "1"
                result = collect_stats(days, force=force)
                log_event(f"后台查询数据统计 {days} 天，错误 {len(result['errors'])} 项")
                self.send_body(200, result)
            elif path == "/admin/api/draft_count":
                result = call_wx(lambda t: http_json(f"{WX_API}/draft/count?access_token={t}"))
                log_event(f"后台查询草稿数 -> {result.get('total_count', result.get('errmsg', ''))}")
                self.send_body(200, result)
            elif path == "/admin/api/refresh_token":
                _, expires_in, _ = get_token(force=True)
                self.send_body(200, {"ok": True, "expires_in": expires_in})
            elif path == "/admin/api/logs":
                lines = []
                try:
                    with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as f:
                        lines = [ln.rstrip() for ln in f.readlines()[-100:]]
                except OSError:
                    pass
                self.send_body(200, {"ok": True, "lines": lines})
            elif path == "/admin/api/shared_key":
                self.send_body(200, {"ok": True, "shared_key": read_file(SHARED_KEY_FILE)})
            elif path == "/admin/api/rotate_shared_key":
                key = secrets.token_hex(24)
                write_secret_file(SHARED_KEY_FILE, key)
                log_event("共享密钥已轮换")
                self.send_body(200, {"ok": True, "shared_key": key})
            elif path == "/admin/api/set_secret":
                req = json.loads(self.read_body().decode("utf-8") or "{}")
                secret = (req.get("secret") or "").strip()
                if not secret:
                    self.send_body(400, {"ok": False, "error": "secret is empty"})
                    return
                write_secret_file(SECRET_FILE, secret)
                _token["value"] = None
                _token["expires_at"] = 0.0
                log_event("AppSecret 已在后台更新")
                self.send_body(200, {"ok": True})
            elif path == "/admin/api/change_password":
                req = json.loads(self.read_body().decode("utf-8") or "{}")
                admin = load_admin()
                if not check_password(admin, req.get("current", "")):
                    self.send_body(400, {"ok": False, "error": "当前密码不对"})
                    return
                if len(req.get("new", "")) < 8:
                    self.send_body(400, {"ok": False, "error": "新密码至少 8 位"})
                    return
                save_admin(admin["username"], req["new"])
                log_event("管理员密码已修改")
                self.send_body(200, {"ok": True})
            else:
                self.send_body(404, {"ok": False, "error": "not found"})
        except NotConfigured:
            self.send_body(503, {"ok": False, "error": "not_configured",
                                 "message": "AppSecret 未设置"})
        except RuntimeError as e:
            try:
                self.send_body(200, json.loads(str(e)))
            except ValueError:
                self.send_body(502, {"ok": False, "error": "wechat request failed"})
        except Exception:
            self.send_body(502, {"ok": False, "error": "relay upstream error"})

    # ----- one-time AppSecret setup -----
    def handle_setup_secret(self, token, method):
        expected = read_file(SETUP_TOKEN_FILE)
        if not expected or not hmac.compare_digest(token, expected):
            self.send_body(404, {"ok": False, "error": "setup link invalid or already used"})
            return
        if method == "GET":
            self.send_body(200, SETUP_SECRET_PAGE, "text/html; charset=utf-8")
            return
        secret = self.read_form().get("secret", "").strip()
        if not secret:
            self.send_body(400, {"ok": False, "error": "secret is empty"})
            return
        write_secret_file(SECRET_FILE, secret)
        try:
            os.remove(SETUP_TOKEN_FILE)
        except OSError:
            pass
        _token["value"] = None
        _token["expires_at"] = 0.0
        log_event("AppSecret 已通过设置页保存")
        self.send_body(200, DONE_PAGE, "text/html; charset=utf-8")

    # ----- API relay for Muse -----
    def handle_api(self):
        shared = read_file(SHARED_KEY_FILE)
        given = self.headers.get("X-Relay-Key", "")
        if not shared or not hmac.compare_digest(given, shared):
            log_event("API 调用鉴权失败")
            self.send_body(401, {"ok": False, "error": "unauthorized"})
            return
        try:
            req = json.loads(self.read_body().decode("utf-8") or "{}")
        except (ValueError, UnicodeDecodeError):
            self.send_body(400, {"ok": False, "error": "invalid JSON"})
            return
        action = req.get("action", "")
        try:
            if action == "status":
                result = {"ok": True, "configured": bool(read_file(SECRET_FILE)),
                          "appid": APPID, "token_cached": bool(_token["value"])}
            elif action == "get_token":
                _, expires_in, cached = get_token()
                result = {"ok": True, "expires_in": expires_in, "cached": cached}
            elif action == "uploadimg":
                content = base64.b64decode(req["content_base64"])
                filename = req.get("filename") or "image.jpg"
                result = call_wx(lambda t: http_multipart(
                    f"{WX_API}/media/uploadimg?access_token={t}", filename, content))
            elif action == "add_material":
                content = base64.b64decode(req["content_base64"])
                filename = req.get("filename") or "image.jpg"
                mtype = req.get("type") or "image"
                extra = {}
                if req.get("description") is not None:
                    extra["description"] = json.dumps(req["description"], ensure_ascii=False)
                result = call_wx(lambda t: http_multipart(
                    f"{WX_API}/material/add_material?access_token={t}&type={mtype}",
                    filename, content, extra))
            elif action == "draft_add":
                payload = req.get("payload") or {"articles": req.get("articles")}
                result = call_wx(lambda t: http_json(
                    f"{WX_API}/draft/add?access_token={t}", payload))
            elif action == "draft_count":
                result = call_wx(lambda t: http_json(
                    f"{WX_API}/draft/count?access_token={t}"))
            elif action == "draft_list":
                result = call_wx(lambda t: http_json(
                    f"{WX_API}/draft/batchget?access_token={t}",
                    {"offset": int(req.get("offset", 0)),
                     "count": min(int(req.get("count", 20)), 20),
                     "no_content": 1 if req.get("no_content", 1) else 0}))
            elif action == "draft_delete":
                result = call_wx(lambda t: http_json(
                    f"{WX_API}/draft/delete?access_token={t}",
                    {"media_id": req.get("media_id", "")}))
            elif action == "datacube":
                result = call_datacube(req.get("api", ""),
                                       req.get("begin_date", ""),
                                       req.get("end_date", ""))
            elif action == "stats":
                result = collect_stats(req.get("days", 7),
                                       force=bool(req.get("force")))
            else:
                self.send_body(400, {"ok": False, "error": f"unknown action: {action}"})
                return
            err = result.get("errcode") if isinstance(result, dict) else None
            log_event(f"API {action} -> {'ok' if not err else 'errcode=' + str(err)}")
            self.send_body(200, result)
        except NotConfigured:
            log_event(f"API {action} -> not_configured")
            self.send_body(503, {"ok": False, "error": "not_configured",
                                 "message": "AppSecret 未设置：请先打开一次性设置页填入 AppSecret"})
        except RuntimeError as e:
            log_event(f"API {action} -> token error")
            try:
                self.send_body(200, json.loads(str(e)))
            except ValueError:
                self.send_body(502, {"ok": False, "error": "wechat token request failed"})
        except KeyError as e:
            self.send_body(400, {"ok": False, "error": f"missing field: {e.args[0]}"})
        except Exception:
            log_event(f"API {action} -> upstream error")
            self.send_body(502, {"ok": False, "error": "relay upstream error"})

    def route(self, method):
        path = urllib.parse.urlparse(self.path).path
        if path == "/" and method == "GET":
            self.handle_root()
        elif path.startswith("/setup-admin/"):
            self.handle_setup_admin(path.rsplit("/", 1)[-1], method)
        elif path == "/login" and method == "POST":
            self.handle_login()
        elif path == "/logout" and method == "POST":
            self.handle_logout()
        elif path.startswith("/admin/api/"):
            self.handle_admin_api(path, method)
        elif path.startswith("/wx-relay/setup/"):
            self.handle_setup_secret(path.rsplit("/", 1)[-1], method)
        elif path in ("/wx-relay/api", "/wx-relay/api/") and method == "POST":
            self.handle_api()
        elif path in ("/wx-relay", "/wx-relay/"):
            self.send_body(200, {"ok": True, "service": "wx-relay",
                                 "configured": bool(read_file(SECRET_FILE))})
        else:
            self.send_body(404, {"ok": False, "error": "not found"})

    def do_GET(self):
        self.route("GET")

    def do_POST(self):
        self.route("POST")


if __name__ == "__main__":
    port = int(os.environ.get("WX_RELAY_PORT", "8731"))
    log_event("wx-relay 服务启动")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
