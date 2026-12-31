#!/bin/bash
set -e
echo "BEFORE: $(date '+%Y-%m-%d %H:%M:%S %Z %z') tz=$(cat /etc/timezone 2>/dev/null || readlink /etc/localtime || echo unknown)"
timedatectl set-timezone Asia/Shanghai 2>/dev/null || ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime
echo "Asia/Shanghai" > /etc/timezone 2>/dev/null || true
install -m 700 /root/relay.py /root/wx-relay/relay.py
install -m 644 /root/wx-relay.service /etc/systemd/system/wx-relay.service
systemctl daemon-reload
systemctl restart wx-relay.service
systemctl reload nginx 2>/dev/null || systemctl restart nginx
sleep 1
echo "AFTER: $(date '+%Y-%m-%d %H:%M:%S %Z %z')"
timedatectl 2>/dev/null | grep -E 'Local time|Time zone' || true
echo "SERVICE_ACTIVE=$(systemctl is-active wx-relay.service)"
KEY=$(cat /root/wx-relay/shared_key)
echo "RELAY_STATUS=$(curl -s -X POST -H "X-Relay-Key: $KEY" http://127.0.0.1:8731/wx-relay/api -d '{"action":"status"}')"
echo "LOG_TAIL:"; tail -3 /root/wx-relay/relay.log
echo "ROOT_TITLE=$(curl -s http://127.0.0.1/ | grep -o '<title>[^<]*</title>' | head -1)"
rm -f /root/relay.py /root/wx-relay.service
