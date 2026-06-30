#!/bin/bash
set -e

SERVER_URL=${1:-"https://your-mdm-server:8443"}
INSTALL_DIR="/opt/openmdm"

echo "[OpenMDM] Installing agent to $INSTALL_DIR..."

mkdir -p $INSTALL_DIR
cp -r ../agent $INSTALL_DIR/
cp -r ../common $INSTALL_DIR/ 2>/dev/null || true

pip3 install -r $INSTALL_DIR/agent/requirements.txt

mkdir -p /etc/openmdm
cat > /etc/openmdm/agent.json <<EOF
{
  "server_url": "$SERVER_URL",
  "device_token": "$(openssl rand -hex 32)",
  "heartbeat_interval": 60,
  "checkin_interval": 300
}
EOF

cp ../systemd/openmdm-agent.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable openmdm-agent
systemctl start openmdm-agent

echo "[OpenMDM] Agent installed and started successfully."
echo "Check status: systemctl status openmdm-agent"