#!/bin/bash
set -e

INSTALL_DIR="/opt/openmdm-server"
CERT_DIR="$INSTALL_DIR/certs"

echo "[OpenMDM] Installing server to $INSTALL_DIR..."

mkdir -p $INSTALL_DIR $CERT_DIR
cp -r ../server/* $INSTALL_DIR/
cp -r ../common $INSTALL_DIR/ 2>/dev/null || true
cp ../web/index.html $INSTALL_DIR/static/ 2>/dev/null || mkdir -p $INSTALL_DIR/static && cp ../web/index.html $INSTALL_DIR/static/

pip3 install -r $INSTALL_DIR/requirements.txt

# Self-signed cert for demo
openssl req -x509 -newkey rsa:4096 -keyout $CERT_DIR/server.key -out $CERT_DIR/server.crt -days 365 -nodes -subj "/CN=openmdm.local" 2>/dev/null || echo "Cert generation skipped (openssl may not be present)"

echo "[OpenMDM] Server installed."
echo "Run: cd $INSTALL_DIR && python3 main.py"