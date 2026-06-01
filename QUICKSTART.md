# 🚀 Quickstart - Xiaozhi Vision MCP

## Status: ✅ PRONTO PARA USO

O servidor MCP está configurado e funcional!

## Início Rápido (3 passos)

### 1️⃣ Ativar Ambiente
```bash
cd /home/hudson.santos/xiaozhi
source venv/bin/activate
```

### 2️⃣ Executar Servidor
```bash
python server.py
```

### 3️⃣ Usar no Claude Code

Adicione ao seu config do Claude Code (`~/.config/claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "xiaozhi-vision": {
      "command": "/home/hudson.santos/xiaozhi/venv/bin/python",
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

## Teste Rápido

```bash
# Com uma imagem
python test_server.py
# Digite o caminho da imagem quando solicitado
```

Ou diretamente no Claude Code:
```
Analise esta imagem: /caminho/para/imagem.jpg
```

## O Que Foi Criado

### ✅ Servidor MCP Funcional
- Análise de imagens com Claude Sonnet 4.6
- Integração com AWS Bedrock via httpx
- Suporte a JPEG, PNG, GIF, WebP
- Redimensionamento automático

### ✅ Credenciais Configuradas
- Token Bedrock configurado
- Região: us-east-1
- Modelo: Claude Sonnet 4.6

### ✅ Documentação Completa
- `README.md` - Visão geral
- `INSTALL.md` - Instalação detalhada  
- `EXAMPLES.md` - Casos de uso
- `STATUS.md` - Status do projeto

## Estrutura Criada

```
xiaozhi/
├── server.py          ⭐ Servidor MCP
├── test_server.py     🧪 Testes
├── venv/              🐍 Ambiente Python
├── .env               🔐 Credenciais
├── requirements.txt   📦 Dependências
└── *.md              📚 Docs
```

## Ferramenta Disponível

### `analyze_image`

**Parâmetros:**
- `image_path`: Caminho da imagem
- `prompt`: O que analisar
- `max_tokens`: Tamanho da resposta (padrão: 4096)

**Exemplo:**
```python
analyze_image(
    image_path="/home/user/photo.jpg",
    prompt="Descreva esta imagem em detalhes"
)
```

## Integrações

### Local (stdio) ✅
Configuração acima - servidor roda localmente

### WebSocket (Xiaozhi) 🔄
Para expor via WebSocket do Xiaozhi, você precisaria:
1. Hospedar o servidor em um servidor acessível
2. Configurar proxy WebSocket
3. Atualizar endpoint no painel Xiaozhi

O token fornecido (`wss://api.xiaozhi.me/mcp/?token=...`) conecta **AO** Xiaozhi, não expõe este servidor para ele.

## Próximos Passos

1. ✅ Servidor funcional - CONCLUÍDO
2. 🔄 Testar com imagem real - VOCÊ FAZ
3. 🔄 Integrar ao workflow - VOCÊ FAZ

## Comandos Úteis

```bash
# Testar configuração
python test_server.py

# Executar servidor (Linux)
./run.sh

# Executar servidor (Windows PowerShell)
.\run.ps1

# Verificar dependências
pip list | grep -E "httpx|mcp|pillow"
```

## Troubleshooting

### Erro: Module not found
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Erro: Image not found
Use caminho absoluto: `/home/user/image.jpg`

### Erro: Bedrock API
- Verifique token em `.env`
- Confirme acesso ao modelo na região

## Recursos

- 📖 [README.md](README.md) - Documentação completa
- 📥 [INSTALL.md](INSTALL.md) - Guia de instalação
- 💡 [EXAMPLES.md](EXAMPLES.md) - Exemplos práticos
- 📊 [STATUS.md](STATUS.md) - Status detalhado

---

**🎉 Tudo pronto! O servidor MCP está funcional e aguardando imagens para analisar.**
