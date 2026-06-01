#!/bin/bash
# Script para executar servidor WebSocket para Xiaozhi

cd "$(dirname "$0")"

# Load credentials
source credentials.env 2>/dev/null || source .env 2>/dev/null

# Run server
source venv/bin/activate
python server_websocket.py
