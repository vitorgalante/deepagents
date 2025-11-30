# Integração com Deep Agents UI

Este guia mostra como executar seu deep agent com a interface web `deep-agents-ui`.

## 📋 Pré-requisitos

1. **Dependências instaladas**
   ```bash
   pip install -r requirements.txt
   ```

2. **Chaves de API configuradas** (no arquivo `.env`)
   - `ANTHROPIC_API_KEY` - **Obrigatória**
   - `TAVILY_API_KEY` - Recomendada para pesquisa na internet

3. **Node.js e Yarn instalados** (para a UI)

## 🚀 Início Rápido

### Passo 1: Configurar Variáveis de Ambiente

Se ainda não fez, crie o arquivo `.env`:

```bash
cp .env.example .env
```

Edite `.env` e adicione suas chaves de API:

```env
ANTHROPIC_API_KEY=sua-chave-anthropic-aqui
TAVILY_API_KEY=sua-chave-tavily-aqui
```

### Passo 2: Iniciar o Servidor LangGraph

No diretório do projeto, execute:

```bash
langgraph dev
```

Você verá uma saída como:

```
╦  ┌─┐┌┐┌┌─┐╔═╗┬─┐┌─┐┌─┐┬ ┬
║  ├─┤││││ ┬║ ╦├┬┘├─┤├─┘├─┤
╩═╝┴ ┴┘└┘└─┘╚═╝┴└─┴ ┴┴  ┴ ┴

- 🚀 API: http://127.0.0.1:2024
- 🎨 Studio UI: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
- 📚 API Docs: http://127.0.0.1:2024/docs
```

✅ O servidor está rodando em **http://127.0.0.1:2024**

### Passo 3: Iniciar a UI

Em um **novo terminal**, navegue até a pasta da UI:

```bash
cd deep-agents-ui
yarn install  # Primeira vez apenas
yarn dev
```

A UI estará disponível em **http://localhost:3000**

### Passo 4: Conectar a UI ao Agente

1. Abra http://localhost:3000 no navegador
2. Na tela de configurações, insira:
   - **Deployment URL**: `http://127.0.0.1:2024`
   - **Assistant ID**: `research`
   - **LangSmith API Key**: (opcional, deixe em branco)

3. Clique em "Connect" ou salve as configurações

### Passo 5: Usar o Agente

Agora você pode interagir com o agente através da interface web! 🎉

**Experimente perguntas como:**
- "Pesquise sobre LangChain Deep Agents e crie um resumo"
- "Quais são as últimas notícias sobre IA?"
- "Analise as diferenças entre GPT-4 e Claude"

## 🎯 Recursos da UI

### 1. Chat Interface
- Interface de chat intuitiva
- Histórico de conversas
- Respostas em tempo real

### 2. File System Viewer
- Visualize arquivos criados pelo agente
- Clique em arquivos para ver o conteúdo
- Acompanhe como o agente organiza informações

### 3. Debug Mode
- Execute o agente passo a passo
- Veja cada decisão e ferramenta usada
- Re-execute etapas específicas

### 4. Settings
- Altere configurações a qualquer momento
- Troque entre diferentes agentes
- Configure chaves de API

## 📁 Arquivos de Configuração

### `langgraph.json`
```json
{
  "dependencies": ["."],
  "graphs": {
    "research": "./agent.py:graph"
  },
  "env": ".env",
  "python_version": "3.11"
}
```

- **dependencies**: Dependências do projeto
- **graphs**: Mapeamento de ID do assistente para o agente
- **env**: Arquivo de variáveis de ambiente
- **python_version**: Versão do Python

### `agent.py`
O agente deployável que a UI usa. Inclui:
- Ferramenta de busca na internet (se configurada)
- Todas as ferramentas built-in do deep agent
- System prompt otimizado para pesquisa

## 🔧 Solução de Problemas

### Erro: "langgraph: command not found"

Instale o langgraph-cli:
```bash
pip install langgraph-cli
```

### Erro: "Failed to connect to deployment"

1. Verifique se o servidor LangGraph está rodando
2. Confirme a URL: `http://127.0.0.1:2024` (não `localhost`)
3. Verifique se não há firewall bloqueando a porta 2024

### Erro: "Assistant ID not found"

1. Verifique o `langgraph.json`
2. O Assistant ID deve ser `research` (conforme definido em "graphs")
3. Reinicie o servidor LangGraph após alterar o arquivo

### Agente não está usando internet search

1. Verifique se `TAVILY_API_KEY` está no `.env`
2. Reinicie o servidor LangGraph
3. Verifique os logs do servidor para mensagens de aviso

### UI não carrega

1. Verifique se o Node.js está instalado: `node --version`
2. Instale as dependências: `cd deep-agents-ui && yarn install`
3. Verifique se a porta 3000 está livre

## 🎨 Personalizando o Agente

### Alterar o System Prompt

Edite `agent.py` e modifique a variável `research_instructions`:

```python
research_instructions = """
Seu prompt personalizado aqui...
"""
```

### Adicionar Ferramentas Personalizadas

```python
def my_custom_tool(param: str) -> str:
    """Descrição da ferramenta."""
    return result

# Adicione à lista de ferramentas
tools = [internet_search, my_custom_tool]
```

### Criar Múltiplos Agentes

No `langgraph.json`, adicione mais agentes:

```json
{
  "graphs": {
    "research": "./agent.py:graph",
    "basic": "./basic_agent.py:graph",
    "custom": "./custom_agent.py:graph"
  }
}
```

## 📊 Monitoramento com LangSmith

Para observabilidade avançada:

1. Obtenha uma chave de API em https://smith.langchain.com/
2. Adicione ao `.env`:
   ```env
   LANGSMITH_API_KEY=lsv2_pt_...
   LANGSMITH_PROJECT=deep-agents-project
   ```
3. Insira a chave na UI
4. Veja traces detalhados em LangSmith

## 🚀 Próximos Passos

1. **Experimente diferentes prompts** para ver como o agente responde
2. **Ative o Debug Mode** para entender o raciocínio do agente
3. **Explore o File System Viewer** para ver como o agente organiza informações
4. **Personalize o agente** com suas próprias ferramentas e prompts
5. **Use LangSmith** para análise detalhada e otimização

## 📚 Recursos Adicionais

- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [Deep Agents Overview](https://docs.langchain.com/oss/python/deepagents/overview)
- [LangSmith](https://docs.langchain.com/langsmith/home)
- [Deep Agents UI GitHub](https://github.com/langchain-ai/deepagents-ui)

---

**Aproveite sua interface de Deep Agent! 🎉**
