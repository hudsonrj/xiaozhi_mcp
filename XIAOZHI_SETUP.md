# 🔌 Conectando ao Xiaozhi WebSocket Endpoint

## Status Atual

✅ **Servidor MCP criado e funcional**  
✅ **Bridge WebSocket implementado**  
✅ **Código no GitHub**: https://github.com/hudsonrj/xiaozhi_mcp  
⚠️ **Aguardando conexão com Xiaozhi**

## Seu Endpoint Xiaozhi

```
wss://api.xiaozhi.me/mcp/?token=eyJhbGciOiJFUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjYxOTY1NiwiYWdlbnRJZCI6MTk1MTIxNiwiZW5kcG9pbnRJZCI6ImFnZW50XzE5NTEyMTYiLCJwdXJwb3NlIjoibWNwLWVuZHBvaW50IiwiaWF0IjoxNzgwMzE4MDM2LCJleHAiOjE4MTE4NzU2MzZ9.Nn18b7k9TuKL-8zAdyyhaCVJg_ecRjgqhPDnq-rd3gLvbFBh-DPLqrQO8OaQFGQB245nzjciOHJUuujiOE_85Q
```

**Expira em**: 2027-05-21

## Arquitetura

### Opção 1: Servidor Local → Cliente Xiaozhi (Atual)

```
┌─────────────────────────────────────┐
│   Seu Computador (Raspberry Pi)     │
│                                      │
│  ┌────────────────────────────┐     │
│  │  server_websocket.py       │     │
│  │  (Cliente WebSocket)       │     │
│  │                             │     │
│  │  - Conecta ao endpoint      │     │
│  │  - Envia ferramentas MCP    │     │
│  │  - Recebe requisições       │     │
│  └──────────┬─────────────────┘     │
│             │                       │
└─────────────┼───────────────────────┘
              │
              │ wss://
              │
┌─────────────▼───────────────────────┐
│     Xiaozhi WebSocket Endpoint      │
│     wss://api.xiaozhi.me/mcp/       │
│                                      │
│  - Recebe tools do seu servidor     │
│  - Agente Xiaozhi usa as tools      │
│  - Envia requests de volta          │
└─────────────────────────────────────┘
```

### Opção 2: Servidor Remoto (Recomendado para Produção)

```
┌─────────────────────────────────────┐
│   Servidor Cloud (VPS/AWS/etc)      │
│                                      │
│  ┌────────────────────────────┐     │
│  │  server_websocket.py       │     │
│  │  (sempre rodando)          │     │
│  │                             │     │
│  │  - Systemd service          │     │
│  │  - Auto-restart             │     │
│  │  - Logs persistentes        │     │
│  └──────────┬─────────────────┘     │
│             │                       │
└─────────────┼───────────────────────┘
              │
              │ wss:// (sempre conectado)
              │
┌─────────────▼───────────────────────┐
│     Xiaozhi WebSocket Endpoint      │
└─────────────────────────────────────┘
```

## Como Conectar

### Método 1: Executar Localmente

```bash
cd /home/hudson.santos/xiaozhi

# Opção A: Script pronto
./run_websocket.sh

# Opção B: Direto com Python
source venv/bin/activate
python server_websocket.py

# Opção C: Com nohup (roda em background)
source venv/bin/activate
nohup python server_websocket.py > websocket.log 2>&1 &
```

**Saída esperada:**
```
============================================================
  Xiaozhi Vision MCP - WebSocket Bridge
============================================================

✅ AWS credentials configured

🔌 Connecting to Xiaozhi endpoint...
   wss://api.xiaozhi.me/mcp/?token=eyJhbGciOiJFUzI1NiIsInR5...
✅ Connected to Xiaozhi!
🎧 Listening for requests...

📤 Sent initialization: {...}
```

### Método 2: Deploy em Servidor Remoto

#### 2.1 Preparar VPS/Cloud Server

```bash
# No servidor remoto
git clone https://github.com/hudsonrj/xiaozhi_mcp.git
cd xiaozhi_mcp

# Instalar dependências
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install websockets

# Configurar credenciais
nano credentials.env
# Adicionar:
# AWS_BEARER_TOKEN_BEDROCK=...
# AWS_REGION=us-east-1
# BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-6
```

#### 2.2 Criar Systemd Service

```bash
sudo nano /etc/systemd/system/xiaozhi-mcp.service
```

Conteúdo:
```ini
[Unit]
Description=Xiaozhi Vision MCP WebSocket Server
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/xiaozhi_mcp
Environment="PATH=/path/to/xiaozhi_mcp/venv/bin"
ExecStart=/path/to/xiaozhi_mcp/venv/bin/python server_websocket.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Habilitar e iniciar
sudo systemctl enable xiaozhi-mcp
sudo systemctl start xiaozhi-mcp

# Ver status
sudo systemctl status xiaozhi-mcp

# Ver logs
sudo journalctl -u xiaozhi-mcp -f
```

## Verificar Conexão

### No seu terminal:

```bash
# Ver se está rodando
ps aux | grep server_websocket

# Ver logs (se usando nohup)
tail -f websocket.log

# Testar manualmente
source venv/bin/activate
python server_websocket.py
```

### No painel Xiaozhi:

1. Acesse seu agente no Xiaozhi
2. Vá para "MCP Endpoint"
3. Você deve ver:
   - **Status**: ✅ Connected
   - **Tools disponíveis**: `analyze_image`

## Testar a Ferramenta

### No Xiaozhi:

Depois de conectado, você pode usar no chat do agente:

```
Analise esta imagem: /caminho/para/imagem.jpg
```

O agente Xiaozhi automaticamente usará a ferramenta `analyze_image` do seu servidor MCP.

## Troubleshooting

### Erro: "Connection refused"

**Causa**: O endpoint Xiaozhi pode não estar aceitando conexões.

**Solução**:
1. Verifique se o token não expirou
2. Confirme que o endpoint está correto
3. Teste conectividade: `curl -I https://api.xiaozhi.me`

### Erro: "AWS credentials not configured"

**Causa**: Credenciais AWS não carregadas.

**Solução**:
```bash
# Criar credentials.env
cat > credentials.env <<EOF
AWS_BEARER_TOKEN_BEDROCK=YOUR_TOKEN
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=us.anthropic.claude-sonnet-4-6
EOF
```

### Servidor desconecta após algum tempo

**Causa**: Conexões WebSocket podem ter timeout.

**Solução**:
- O código já tem auto-reconnect
- Use Systemd (Método 2) para restart automático
- Verifique logs para identificar causa

### "Not Connected" no Xiaozhi

**Possíveis causas**:
1. Servidor não está rodando
2. Token expirado
3. Xiaozhi espera que VOCÊ hospede um servidor, não conecte ao deles

**Importante**: Verifique na documentação do Xiaozhi se:
- O endpoint é para **conectar AO** Xiaozhi (cliente)
- Ou se você deve **expor um servidor** para o Xiaozhi conectar (servidor)

## Arquitetura Alternativa: Você como Servidor

Se o Xiaozhi espera conectar ao SEU servidor:

```
┌─────────────────────────────────────┐
│     Xiaozhi Platform                │
│  (cliente WebSocket)                │
│                                      │
│  Conecta em:                        │
│  wss://seu-servidor.com:8000/mcp    │
└──────────┬──────────────────────────┘
           │
           │ wss://
           │
┌──────────▼──────────────────────────┐
│   Seu Servidor (público)            │
│                                      │
│  ┌────────────────────────────┐     │
│  │  WebSocket Server          │     │
│  │  (aceita conexões)         │     │
│  │                             │     │
│  │  - Escuta em porta pública  │     │
│  │  - Aguarda conexão Xiaozhi  │     │
│  │  - Serve ferramentas MCP    │     │
│  └────────────────────────────┘     │
└─────────────────────────────────────┘
```

Neste caso, você precisa:
1. Servidor com IP público
2. Certificado SSL (Let's Encrypt)
3. Implementar servidor WebSocket (não cliente)

## Próximos Passos

1. ✅ Execute `./run_websocket.sh`
2. 🔄 Verifique logs de conexão
3. 🔄 Confirme status no painel Xiaozhi
4. 🔄 Teste com uma imagem

## Recursos

- **GitHub**: https://github.com/hudsonrj/xiaozhi_mcp
- **Documentação**: README.md, INSTALL.md
- **Exemplos**: EXAMPLES.md

---

**Status do Projeto**: 95% completo  
**Falta apenas**: Confirmar conexão com Xiaozhi e testar ferramenta
