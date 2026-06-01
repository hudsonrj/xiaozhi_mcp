# Xiaozhi Vision MCP Server

Servidor MCP para análise de imagens usando Claude Sonnet 4.6 via AWS Bedrock.

## Recursos

- ✨ Análise de imagens com Claude Sonnet 4.6
- 🔐 Autenticação via AWS Bedrock Bearer Token
- 🖼️ Suporte para múltiplos formatos (JPEG, PNG, GIF, WebP)
- 📏 Redimensionamento automático de imagens grandes
- 🚀 Comunicação assíncrona com httpx

## Instalação

1. Instalar dependências:
```bash
pip install -e .
```

2. Configurar variáveis de ambiente:
```bash
cp .env.example .env
# Edite .env com suas credenciais
```

## Configuração

### Variáveis de Ambiente

- `AWS_BEARER_TOKEN_BEDROCK`: Token de autenticação do Bedrock
- `AWS_REGION`: Região AWS (padrão: us-east-1)
- `BEDROCK_MODEL_ID`: ID do modelo (padrão: us.anthropic.claude-sonnet-4-6)

### Configuração no Claude Code

Adicione ao seu `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "xiaozhi-vision": {
      "command": "python",
      "args": ["/home/hudson.santos/xiaozhi/server.py"],
      "env": {
        "AWS_BEARER_TOKEN_BEDROCK": "seu_token_aqui",
        "AWS_REGION": "us-east-1",
        "BEDROCK_MODEL_ID": "us.anthropic.claude-sonnet-4-6"
      }
    }
  }
}
```

### Configuração com WebSocket (Xiaozhi)

Para conectar ao endpoint WebSocket do Xiaozhi, configure o cliente MCP:

```json
{
  "mcpServers": {
    "xiaozhi-vision": {
      "url": "wss://api.xiaozhi.me/mcp/?token=YOUR_TOKEN",
      "transport": "websocket"
    }
  }
}
```

## Uso

### Ferramenta: analyze_image

Analisa uma imagem e responde perguntas sobre seu conteúdo.

**Parâmetros:**
- `image_path` (string, obrigatório): Caminho para o arquivo de imagem
- `prompt` (string, obrigatório): Pergunta ou instrução sobre a imagem
- `max_tokens` (integer, opcional): Máximo de tokens na resposta (padrão: 4096)

**Exemplos:**

```python
# Análise geral
analyze_image(
    image_path="/path/to/image.jpg",
    prompt="O que você vê nesta imagem?"
)

# Leitura de texto
analyze_image(
    image_path="/path/to/document.png",
    prompt="Leia todo o texto visível nesta imagem"
)

# Identificação de objetos
analyze_image(
    image_path="/path/to/photo.jpg",
    prompt="Liste todos os objetos que você identifica nesta foto"
)

# Descrição detalhada
analyze_image(
    image_path="/path/to/scene.jpg",
    prompt="Descreva esta cena em detalhes, incluindo cores, composição e atmosfera"
)
```

## Execução Manual

Para testar o servidor diretamente:

```bash
python server.py
```

O servidor iniciará no modo stdio e aguardará comandos MCP via stdin/stdout.

## Estrutura do Projeto

```
xiaozhi/
├── server.py           # Servidor MCP principal
├── pyproject.toml      # Configuração do projeto
├── .env                # Variáveis de ambiente (não versionado)
├── .env.example        # Exemplo de configuração
├── .gitignore          # Arquivos ignorados pelo git
└── README.md           # Este arquivo
```

## Limitações

- Tamanho máximo de imagem: redimensionada automaticamente para 2048x2048
- Timeout de requisição: 300 segundos
- Formatos suportados: JPEG, PNG, GIF, WebP
- Imagens RGBA/LA/P são convertidas para RGB automaticamente

## Troubleshooting

### Erro de autenticação
Verifique se o `AWS_BEARER_TOKEN_BEDROCK` está configurado corretamente.

### Erro de modelo não encontrado
Confirme que o `BEDROCK_MODEL_ID` está correto e que você tem acesso ao modelo na região especificada.

### Imagem muito grande
As imagens são redimensionadas automaticamente, mas se ainda houver problemas, tente reduzir manualmente antes de processar.

## Segurança

⚠️ **IMPORTANTE**: Nunca commite o arquivo `.env` com suas credenciais reais. Use `.env.example` como template.
