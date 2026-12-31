#!/bin/bash
set -e
install -m 700 /root/relay.py /root/wx-relay/relay.py
if [ ! -f /root/wx-relay/admin.json ]; then
  python3 -c "import secrets;print(secrets.token_urlsafe(24),end='')" > /root/wx-relay/admin_setup_token
  chmod 600 /root/wx-relay/admin_setup_token
fi
python3 - <<'PY'
import re
path = '/root/conf/nginx.conf'
conf = open(path).read()
orig = conf
proxy_block = """    location / {
        proxy_pass http://127.0.0.1:8731;
        proxy_http_version 1.1;
        proxy_set_header Host $http_host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $http_x_forwarded_proto;
        client_max_body_size 32M;
        proxy_read_timeout 120s;
        access_log off;
    }
"""
# Replace the static welcome-page location with the admin-panel proxy.
conf, n = re.subn(
    r"    # Static site \(default\)[^\n]*\n    location / \{\n        try_files \$uri \$uri/ =404;\n    \}\n",
    proxy_block, conf)
print('static location replaced:', n)
# Drop static-asset cache locations so nothing intercepts admin paths.
conf, n1 = re.subn(
    r"\n    location ~\* \\\.\(\?:jpg\|jpeg\|gif\|png\|webp\|avif\|ico\|svg\|woff2\?\|ttf\|otf\|mp4\|webm\)\$ \{.*?\n    \}\n",
    "\n", conf, flags=re.S)
conf, n2 = re.subn(
    r"\n    location ~\* \\\.\(\?:js\|css\)\$ \{.*?\n    \}\n",
    "\n", conf, flags=re.S)
print('asset locations removed:', n1, n2)
if conf != orig:
    open(path + '.bak-admin', 'w').write(orig)
    open(path, 'w').write(conf)
PY
systemctl daemon-reload
systemctl restart wx-relay.service
nginx -t
systemctl reload nginx
sleep 1
echo "SERVICE_ACTIVE=$(systemctl is-active wx-relay.service)"
echo "ROOT_TITLE=$(curl -s http://127.0.0.1/ | grep -o '<title>[^<]*</title>' | head -1)"
echo "SETUP_ADMIN_TITLE=$(curl -s "http://127.0.0.1/setup-admin/$(cat /root/wx-relay/admin_setup_token 2>/dev/null)" | grep -o '<title>[^<]*</title>' | head -1)"
KEY=$(cat /root/wx-relay/shared_key)
echo "RELAY_STATUS=$(curl -s -X POST -H "X-Relay-Key: $KEY" http://127.0.0.1:8731/wx-relay/api -d '{"action":"status"}')"
echo "DRAFT_COUNT=$(curl -s -X POST -H "X-Relay-Key: $KEY" http://127.0.0.1:8731/wx-relay/api -d '{"action":"draft_count"}')"
echo "STATUS_JSON_HTTP=$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1/status.json)"
ls -la /root/app/ /root/wx-relay/
rm -f /root/relay.py
