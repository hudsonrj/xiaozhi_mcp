# Exemplos de Uso - Xiaozhi Vision MCP

## Exemplos de Prompts para Análise de Imagens

### 1. Análise Geral

```python
analyze_image(
    image_path="/path/to/photo.jpg",
    prompt="Descreva esta imagem em detalhes."
)
```

**Use quando**: Você quer uma descrição completa da imagem.

---

### 2. Extração de Texto (OCR)

```python
analyze_image(
    image_path="/path/to/document.png",
    prompt="Extraia todo o texto visível nesta imagem. Mantenha a formatação original."
)
```

**Use quando**: Precisa ler texto de documentos, capturas de tela, placas, etc.

---

### 3. Identificação de Objetos

```python
analyze_image(
    image_path="/path/to/scene.jpg",
    prompt="Liste todos os objetos que você identifica nesta imagem, organizados por categoria."
)
```

**Use quando**: Precisa catalogar ou inventariar itens em uma imagem.

---

### 4. Análise Técnica

```python
analyze_image(
    image_path="/path/to/diagram.png",
    prompt="Esta é uma imagem de um diagrama técnico. Explique sua estrutura e componentes."
)
```

**Use quando**: Analisando diagramas, arquitetura, fluxogramas, etc.

---

### 5. Análise de UI/UX

```python
analyze_image(
    image_path="/path/to/interface.png",
    prompt="Analise esta interface de usuário. Identifique elementos, layout e sugira melhorias de usabilidade."
)
```

**Use quando**: Revisando designs de interface.

---

### 6. Análise de Código (Screenshot)

```python
analyze_image(
    image_path="/path/to/code_screenshot.png",
    prompt="Extraia e analise o código nesta imagem. Identifique a linguagem, o que ele faz e possíveis problemas."
)
```

**Use quando**: Precisa entender código de uma imagem/screenshot.

---

### 7. Comparação Visual

```python
# Primeira imagem
analyze_image(
    image_path="/path/to/before.jpg",
    prompt="Descreva os elementos principais desta imagem para comparação posterior."
)

# Segunda imagem
analyze_image(
    image_path="/path/to/after.jpg",
    prompt="Descreva os elementos principais desta imagem e compare com a descrição anterior: [inserir descrição]"
)
```

**Use quando**: Comparando versões, mudanças, diferenças.

---

### 8. Análise de Dados Visuais

```python
analyze_image(
    image_path="/path/to/chart.png",
    prompt="Analise este gráfico. Extraia os dados principais, tendências e insights."
)
```

**Use quando**: Interpretando gráficos, tabelas, dashboards.

---

### 9. Tradução de Texto em Imagem

```python
analyze_image(
    image_path="/path/to/foreign_text.jpg",
    prompt="Identifique o idioma do texto nesta imagem, traduza para português e forneça o texto original."
)
```

**Use quando**: Traduzindo placas, menus, documentos em outros idiomas.

---

### 10. Verificação de Qualidade

```python
analyze_image(
    image_path="/path/to/product.jpg",
    prompt="Analise esta imagem de produto. Identifique possíveis defeitos, problemas de qualidade ou inconsistências."
)
```

**Use quando**: Controle de qualidade, inspeção de produtos.

---

## Exemplos de Integração

### Uso no Claude Code

Quando você configurar o servidor MCP no Claude Code, pode simplesmente pedir:

```
"Analise esta imagem: /home/user/photo.jpg"
```

O Claude Code automaticamente chamará a ferramenta `analyze_image`.

---

### Script Python Personalizado

```python
import asyncio
from server import analyze_image_with_bedrock

async def batch_analyze_images(image_paths: list[str], prompt: str):
    """Analisa múltiplas imagens com o mesmo prompt."""
    tasks = [
        analyze_image_with_bedrock(path, prompt)
        for path in image_paths
    ]
    results = await asyncio.gather(*tasks)
    return results

# Uso
images = [
    "/path/to/image1.jpg",
    "/path/to/image2.jpg",
    "/path/to/image3.jpg"
]

results = asyncio.run(
    batch_analyze_images(images, "Descreva esta imagem em uma frase.")
)

for img, result in zip(images, results):
    print(f"{img}: {result}")
```

---

## Dicas de Uso

### 1. Seja Específico no Prompt
❌ Ruim: "O que é isso?"
✅ Bom: "Identifique o tipo de documento, extraia todas as informações visíveis e organize em tópicos."

### 2. Ajuste max_tokens
- Análise simples: 512-1024 tokens
- Análise detalhada: 2048-4096 tokens
- Extração extensa: 4096+ tokens

### 3. Formatos Suportados
- ✅ JPEG/JPG
- ✅ PNG
- ✅ GIF
- ✅ WebP
- ❌ TIFF (converter antes)
- ❌ BMP (converter antes)

### 4. Otimização de Imagens
- Imagens grandes são redimensionadas automaticamente
- Para melhor performance, redimensione para no máximo 2048x2048
- Use JPEG para fotos (menor tamanho)
- Use PNG para capturas de tela com texto (melhor qualidade)

### 5. Contexto é Importante
Forneça contexto no prompt:
```python
analyze_image(
    image_path="dashboard.png",
    prompt="Esta é uma captura de tela de um dashboard de métricas de e-commerce.
    Extraia todas as métricas visíveis e identifique tendências preocupantes."
)
```

---

## Casos de Uso Reais

### 📸 Documentação Automática
Tire fotos de equipamentos, documentos, processos e extraia informações automaticamente.

### 🏗️ Inspeção e Manutenção
Analise fotos de equipamentos para identificar problemas, desgaste ou necessidade de manutenção.

### 📊 Análise de Relatórios
Converta gráficos e relatórios em imagens para texto estruturado e insights.

### 🌐 Acessibilidade
Gere descrições detalhadas de imagens para usuários com deficiência visual.

### 🔍 Pesquisa Visual
Analise grandes volumes de imagens para categorização, busca e organização.

### 🎨 Análise de Design
Revise designs, mockups e protótipos com feedback automático.

### 📱 Teste de Apps
Capture telas de aplicativos e analise automaticamente para testes de UI.

### 🗺️ Processamento de Mapas
Extraia informações de mapas, plantas baixas, diagramas geográficos.

---

## Troubleshooting de Exemplos

### Resultado vazio ou genérico
**Problema**: O prompt é muito vago.
**Solução**: Seja mais específico sobre o que você quer extrair.

### Texto não detectado
**Problema**: Imagem de baixa qualidade ou texto muito pequeno.
**Solução**: Use imagem de maior resolução ou especifique no prompt: "Há texto pequeno na imagem, tente ler com atenção."

### Análise incompleta
**Problema**: `max_tokens` muito baixo.
**Solução**: Aumente para 4096 ou mais.

### Erro de formato
**Problema**: Formato de imagem não suportado.
**Solução**: Converta para JPEG ou PNG usando Pillow ou ferramentas externas.

---

## Recursos Adicionais

- **README.md**: Documentação completa do projeto
- **INSTALL.md**: Guia de instalação passo a passo
- **test_server.py**: Script para testar a configuração
- **config_example.json**: Exemplos de configuração MCP

---

## Contribuindo

Se você tem exemplos interessantes de uso, compartilhe! Crie um pull request ou abra uma issue.
