# Script PowerShell para executar o servidor MCP Xiaozhi Vision

# Definir variáveis de ambiente
# Load credentials from file or use placeholder
if (Test-Path "$PSScriptRoot\credentials.env") {
    Get-Content "$PSScriptRoot\credentials.env" | ForEach-Object {
        if ($_ -match '^([^=]+)=(.+)$') { Set-Item -Path "env:$($matches[1])" -Value $matches[2] }
    }
} else {
    $env:AWS_BEARER_TOKEN_BEDROCK="YOUR_AWS_BEDROCK_TOKEN_HERE"
}
$env:AWS_REGION="us-east-1"
$env:BEDROCK_MODEL_ID="us.anthropic.claude-sonnet-4-6"
$env:CLAUDE_CODE_USE_BEDROCK="1"

# Executar servidor
python server.py
