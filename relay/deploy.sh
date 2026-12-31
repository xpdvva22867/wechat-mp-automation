#!/bin/bash
set -e
echo "EGRESS_IP=$(curl -s --max-time 10 https://api.ipify.org)"
echo "EGRESS_IP2=$(curl -s --max-time 10 https://ifconfig.me)"
mkdir -p /root/wx-relay
chmod 700 /root/wx-relay
install -m 700 /root/relay.py /root/wx-relay/relay.py
install -m 644 /root/wx-relay.service /etc/systemd/system/wx-relay.service
python3 - <<'PY'
import os, secrets
def ensure(path, value, force=False):
    if force or not os.path.exists(path):
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        os.write(fd, value.encode())
        os.close(fd)
        os.chmod(path, 0o600)
ensure('/root/wx-relay/shared_key', secrets.token_hex(24))
# Fresh one-time setup link on each deploy until the secret is configured.
if not os.path.exists('/root/wx-relay/appsecret'):
    ensure('/root/wx-relay/setup_token', secrets.token_urlsafe(24), force=True)
PY
python3 - <<'PY'
path = '/root/conf/nginx.conf'
conf = open(path).read()
if '/wx-relay/' not in conf:
    block = """    location /wx-relay/ {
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
    marker = '    # Static site'
    assert marker in conf, 'static site marker not found'
    open(path + '.bak-wxrelay', 'w').write(conf)
    open(path, 'w').write(conf.replace(marker, block + marker, 1))
    print('nginx: wx-relay location added')
else:
    print('nginx: wx-relay location already present')
PY
systemctl daemon-reload
systemctl enable wx-relay.service >/dev/null 2>&1 || true
systemctl restart wx-relay.service
nginx -t
systemctl reload nginx
sleep 1
echo "SERVICE_ACTIVE=$(systemctl is-active wx-relay.service)"
echo "SERVICE_ENABLED=$(systemctl is-enabled wx-relay.service)"
ss -tln | grep 8731 || true
echo "HEALTH=$(curl -s http://127.0.0.1:8731/wx-relay/)"
KEY=$(cat /root/wx-relay/shared_key)
echo "STATUS=$(curl -s -X POST -H "X-Relay-Key: $KEY" http://127.0.0.1:8731/wx-relay/api -d '{"action":"status"}')"
echo "UNCONFIGURED_TEST=$(curl -s -w ' [%{http_code}]' -X POST -H "X-Relay-Key: $KEY" http://127.0.0.1:8731/wx-relay/api -d '{"action":"draft_count"}')"
echo "SHARED_KEY=$KEY"
echo "SETUP_TOKEN=$(cat /root/wx-relay/setup_token 2>/dev/null)"
ls -l /root/wx-relay/
echo "WELCOME_TITLE=$(curl -s http://127.0.0.1/ | grep -o '<title>[^<]*</title>' | head -1)"
echo "STATUS_JSON_OK=$(test -f /root/app/status.json && echo yes)"
rm -f /root/relay.py /root/wx-relay.service
