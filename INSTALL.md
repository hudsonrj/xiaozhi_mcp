# Guia de Instalação Rápida

## 1. Instalar Dependências

```bash
cd /home/hudson.santos/xiaozhi
pip install -r requirements.txt
```

Ou usando pyproject.toml:

```bash
pip install -e .
```

## 2. Verificar Configuração

```bash
python test_server.py
```

Este comando irá:
- ✅ Verificar se as variáveis de ambiente estão configuradas
- ✅ Testar a codificação de imagens
- ✅ Testar a análise com Bedrock (se você fornecer uma imagem)

## 3. Executar o Servidor

### Opção A: Usando script shell (Linux/Mac)

```bash
./run.sh
```

### Opção B: Usando PowerShell (Windows)

```powershell
.\run.ps1
```

### Opção C: Diretamente com Python

```bash
python server.py
```

## 4. Configurar no Claude Code

### Método 1: Configuração Local (stdio)

Edite seu arquivo de configuração do Claude Code e adicione:

```json
{
  "mcpServers": {
    "xiaozhi-vision": {
      "command": "python",
      "args": ["/home/hudson.santos/xiaozhi/server.py"],
      "env": {
        "AWS_BEARER_TOKEN_BEDROCK": "YOUR_AWS_BEDROCK_TOKEN_HERE",
        "AWS_REGION": "us-east-1",
        "BEDROCK_MODEL_ID": "us.anthropic.claude-sonnet-4-6",
        "CLAUDE_CODE_USE_BEDROCK": "1"
      }
    }
  }
}
```

### Método 2: Conexão WebSocket (Xiaozhi)

Para usar com o endpoint WebSocket do Xiaozhi:

```json
{
  "mcpServers": {
    "xiaozhi-vision": {
      "url": "wss://api.xiaozhi.me/mcp/?token=eyJhbGciOiJFUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjYxOTY1NiwiYWdlbnRJZCI6MTk1MTIxNiwiZW5kcG9pbnRJZCI6ImFnZW50XzE5NTEyMTYiLCJwdXJwb3NlIjoibWNwLWVuZHBvaW50IiwiaWF0IjoxNzgwMzEyMzU0LCJleHAiOjE4MTE4Njk5NTR9.VlvWQOSpJfeqK1856zM4WD-QMmKFQp4Lf1GFR8Bmk_gubmqxPXBRQE0iq3-O-9mxhYG646AV33yNlDYHlW0sZg",
      "transport": "websocket"
    }
  }
}
```

**Nota**: Para WebSocket, o servidor MCP precisa estar rodando no servidor remoto do Xiaozhi, não localmente.

## 5. Testar a Ferramenta

Após configurar, você pode testar a ferramenta no Claude Code:

```
Analise esta imagem: /caminho/para/sua/imagem.jpg
O que você vê nela?
```

O Claude Code automaticamente usará a ferramenta `analyze_image` do servidor MCP.

## Localização dos Arquivos de Configuração

### Linux/Mac
- Claude Desktop: `~/.config/claude/claude_desktop_config.json`
- Claude Code CLI: `~/.config/claude-code/config.json`

### Windows
- Claude Desktop: `%APPDATA%\Claude\claude_desktop_config.json`
- Claude Code CLI: `%APPDATA%\claude-code\config.json`

## Troubleshooting

### Erro: "AWS_BEARER_TOKEN_BEDROCK not configured"
- Verifique se as variáveis de ambiente estão definidas corretamente
- Execute `python test_server.py` para diagnosticar

### Erro: "Image file not found"
- Verifique se o caminho da imagem está correto e o arquivo existe
- Use caminhos absolutos para evitar problemas

### Erro: "Bedrock API error"
- Verifique se seu token está válido e não expirou
- Confirme que você tem acesso ao modelo Claude Sonnet 4.6 na região especificada
- Verifique a conectividade com a internet

### Servidor não inicia
- Confirme que todas as dependências estão instaladas: `pip install -r requirements.txt`
- Verifique se não há erros de sintaxe: `python -m py_compile server.py`

## Próximos Passos

1. Teste com diferentes tipos de imagens
2. Experimente diferentes prompts de análise
3. Ajuste o `max_tokens` conforme necessário
4. Integre com seus workflows existentes

## Suporte

Para problemas ou dúvidas:
1. Verifique os logs do servidor
2. Execute o teste de diagnóstico: `python test_server.py`
3. Consulte o README.md para mais detalhes
