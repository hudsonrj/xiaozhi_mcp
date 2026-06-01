#!/bin/bash
# Script para executar o servidor MCP Xiaozhi Vision

# Definir variáveis de ambiente
# Load credentials from file
source "$(dirname "$0")/credentials.env" 2>/dev/null || export AWS_BEARER_TOKEN_BEDROCK="YOUR_AWS_BEDROCK_TOKEN_HERE"
export AWS_REGION="us-east-1"
export BEDROCK_MODEL_ID="us.anthropic.claude-sonnet-4-6"
export CLAUDE_CODE_USE_BEDROCK="1"

# Executar servidor
python server.py
