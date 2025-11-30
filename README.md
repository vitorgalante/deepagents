# LangChain Deep Agents Project

Um projeto completo demonstrando o uso de **Deep Agents** do LangChain - agentes avançados com capacidades de planejamento, uso de ferramentas, gerenciamento de contexto e delegação de tarefas.

## 🌟 O que são Deep Agents?

Deep Agents são agentes de IA avançados que podem:

- **📋 Planejar e decompor tarefas** usando a ferramenta `write_todos`
- **💾 Gerenciar contexto** através de ferramentas de sistema de arquivos (`write_file`, `read_file`, `edit_file`)
- **🤝 Delegar trabalho** criando subagentes especializados com a ferramenta `task`
- **🔧 Usar ferramentas personalizadas** para estender suas capacidades
- **🧠 Manter memória** entre conversas e threads

## 📁 Estrutura do Projeto

```
lang-chain-deep-agent/
├── agent.py                 # Agente pesquisador (deployável)
├── agente.py                # Exemplo principal
├── config.py                # Gerenciamento de configuração
├── langgraph.json           # Configuração do LangGraph
├── requirements.txt         # Dependências do projeto
├── Dockerfile              # Containerização do agente
├── docker-compose.yml       # Orquestração Docker
├── .dockerignore           # Arquivos ignorados no Docker
├── agents/                 # Agentes especializados
│   ├── __init__.py
│   ├── analyst_agent.py    # Agente analista de dados
│   ├── code_agent.py       # Agente desenvolvedor
│   ├── writer_agent.py     # Agente escritor
│   └── coordinator_agent.py # Agente coordenador
├── examples/               # Exemplos diversos
│   ├── basic_agent.py      # Exemplo básico
│   ├── research_agent.py   # Agente de pesquisa com busca na internet
│   ├── custom_tools_agent.py # Agente com ferramentas personalizadas
│   ├── multi_model_agent.py  # Uso de diferentes modelos LLM
│   └── subagent_example.py   # Delegação de tarefas com subagentes
├── utils/                  # Utilitários
│   ├── __init__.py
│   └── tools.py            # Ferramentas reutilizáveis
├── docs/                   # Documentação técnica
│   ├── ARCHITECTURE.md     # Arquitetura dos Deep Agents
│   ├── EXAMPLES.md         # Guia detalhado dos exemplos
│   └── UI_INTEGRATION.md   # Como usar a interface web
├── documentação/           # Documentação completa (Nova!)
│   ├── GUIA_COMPLETO.md    # Guia principal completo
│   ├── CRIANDO_AGENTES.md  # Guia de criação de agentes
│   └── DOCKER.md           # Guia de containerização
└── deep-agents-ui/         # Interface web
```

## 🚀 Início Rápido

### 1. Instalar Dependências

```bash
# Criar ambiente virtual (recomendado)
python -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

### 2. Configurar Chaves de API

```bash
# Copiar template de configuração
cp .env.example .env

# Editar .env e adicionar suas chaves de API
```

**Chaves necessárias:**

- `ANTHROPIC_API_KEY` - **Obrigatória** para o modelo padrão (Claude)
- `TAVILY_API_KEY` - Necessária para exemplos com busca na internet
- `OPENAI_API_KEY` - Opcional, para usar modelos GPT
- `GOOGLE_API_KEY` - Opcional, para usar modelos Gemini

**Onde obter as chaves:**

- Anthropic: https://console.anthropic.com/
- Tavily: https://tavily.com/ (tem plano gratuito)
- OpenAI: https://platform.openai.com/
- Google: https://ai.google.dev/

### 3. Executar Exemplos

```bash
# Verificar configuração
python config.py

# Exemplo principal
python agente.py

# Exemplo básico
python examples/basic_agent.py

# Agente de pesquisa (requer TAVILY_API_KEY)
python examples/research_agent.py

# Ferramentas personalizadas
python examples/custom_tools_agent.py

# Múltiplos modelos
python examples/multi_model_agent.py

# Subagentes
python examples/subagent_example.py
```

## 📚 Exemplos Incluídos

### 1. **Basic Agent** (`examples/basic_agent.py`)
Demonstra o uso mais simples de um deep agent com configuração mínima.

```python
from deepagents import create_deep_agent

agent = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    system_prompt="You are a helpful AI assistant."
)

result = agent.invoke({
    "messages": [{"role": "user", "content": "Your query here"}]
})
```

### 2. **Research Agent** (`examples/research_agent.py`)
Agente configurado para pesquisa com busca na internet usando Tavily.

**Capacidades:**
- Busca na internet
- Planejamento de pesquisa
- Gerenciamento de arquivos para contexto
- Síntese de informações

### 3. **Custom Tools Agent** (`examples/custom_tools_agent.py`)
Demonstra como criar e usar ferramentas personalizadas.

**Ferramentas incluídas:**
- `calculator` - Avaliação segura de expressões matemáticas
- `text_analyzer` - Análise de estatísticas de texto

### 4. **Multi-Model Agent** (`examples/multi_model_agent.py`)
Mostra como usar diferentes provedores de LLM.

**Modelos suportados:**
- Anthropic Claude
- OpenAI GPT
- Google Gemini

### 5. **Subagent Example** (`examples/subagent_example.py`)
Demonstra delegação de tarefas usando subagentes.

**Casos de uso:**
- Isolamento de contexto
- Execução paralela
- Processamento especializado

## 🛠️ Ferramentas Integradas

Todos os deep agents têm acesso automático a:

- `write_todos` - Atualizar lista de tarefas do agente
- `ls` - Listar arquivos no sistema de arquivos do agente
- `read_file` - Ler arquivo do sistema de arquivos
- `write_file` - Escrever novo arquivo
- `edit_file` - Editar arquivo existente
- `task` - Criar subagente para tarefa específica

## 🔧 Criando Ferramentas Personalizadas

```python
def my_custom_tool(param: str) -> str:
    """Descrição da ferramenta (será vista pelo agente)."""
    # Sua lógica aqui
    return result

agent = create_deep_agent(
    tools=[my_custom_tool],
    system_prompt="Instruções sobre como usar a ferramenta..."
)
```

## 📖 Documentação

### 📚 Documentação Completa (Nova!)

**Guia completo para evoluir e expandir seus Deep Agents:**

- **[GUIA_COMPLETO.md](documentação/GUIA_COMPLETO.md)** - Guia principal completo
  - Visão geral do projeto e arquitetura
  - Como funciona o agente atual
  - Diferença entre agentes e subagentes
  - Como criar múltiplos agentes especializados
  - Configuração e integração com deep-agents-ui
  - Containerização com Docker

- **[CRIANDO_AGENTES.md](documentação/CRIANDO_AGENTES.md)** - Guia prático de criação
  - Template básico de agente
  - Como adicionar ferramentas personalizadas
  - System prompts eficazes
  - Exemplos práticos por tipo de agente
  - Boas práticas e troubleshooting

- **[DOCKER.md](documentação/DOCKER.md)** - Guia de containerização
  - Dockerfile explicado
  - Docker Compose setup
  - Variáveis de ambiente
  - Deploy em produção

### 📋 Documentação Técnica

- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - Arquitetura e funcionamento interno
- [EXAMPLES.md](docs/EXAMPLES.md) - Guia detalhado de cada exemplo
- [UI_INTEGRATION.md](docs/UI_INTEGRATION.md) - Como usar a interface web
- [Documentação Oficial](https://docs.langchain.com/oss/python/deepagents/overview)

## 🖥️ Interface Web (UI)

Este projeto inclui integração com a **deep-agents-ui** para interação visual com o agente!

### Início Rápido da UI

1. **Instalar dependências** (se ainda não fez):
   ```bash
   pip install -r requirements.txt
   ```

2. **Configurar API keys** no arquivo `.env`

3. **Iniciar o servidor LangGraph**:
   ```bash
   langgraph dev
   ```
   
   O servidor estará em: http://127.0.0.1:2024

4. **Iniciar a UI** (em outro terminal):
   ```bash
   cd deep-agents-ui
   yarn install  # Primeira vez apenas
   yarn dev
   ```
   
   A UI estará em: http://localhost:3000

5. **Conectar na UI**:
   - Deployment URL: `http://127.0.0.1:2024`
   - Assistant ID: Escolha um dos agentes disponíveis:
     - `research` - Agente pesquisador (padrão)
     - `analyst` - Agente analista de dados
     - `code` - Agente desenvolvedor
     - `writer` - Agente escritor
     - `coordinator` - Agente coordenador

### Recursos da UI

- ✅ Interface de chat intuitiva
- ✅ Visualizador de sistema de arquivos do agente
- ✅ Modo debug para execução passo a passo
- ✅ Visualização de arquivos criados pelo agente

📚 **Guias disponíveis**:
- [UI_INTEGRATION.md](docs/UI_INTEGRATION.md) - Integração com UI
- [GUIA_COMPLETO.md](documentação/GUIA_COMPLETO.md) - Guia completo do projeto
- [CRIANDO_AGENTES.md](documentação/CRIANDO_AGENTES.md) - Como criar novos agentes

## 🐛 Solução de Problemas

### Erro: "ANTHROPIC_API_KEY not found"
- Verifique se o arquivo `.env` existe e contém a chave
- Certifique-se de que a chave está no formato correto
- Execute `python config.py` para verificar o status

### Erro: "TAVILY_API_KEY not found" (research_agent)
- O agente de pesquisa requer uma chave Tavily
- Obtenha uma chave gratuita em https://tavily.com/
- Adicione ao arquivo `.env`

### Agente não está usando ferramentas
- Verifique se as instruções no `system_prompt` mencionam as ferramentas
- Certifique-se de que a tarefa realmente requer o uso de ferramentas
- Alguns modelos são melhores em usar ferramentas que outros

### Importação de módulos falha
- Certifique-se de estar no diretório raiz do projeto
- Verifique se o ambiente virtual está ativado
- Execute `pip install -r requirements.txt` novamente

## 🌐 Recursos

- [LangChain Deep Agents Docs](https://docs.langchain.com/oss/python/deepagents/overview)
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangSmith](https://docs.langchain.com/langsmith/home) - Observabilidade
- [Tavily Search API](https://tavily.com/)

## 📝 Licença

Este projeto é fornecido como exemplo educacional. Consulte a documentação do LangChain para termos de uso.

## 🐳 Docker (Nova!)

Este projeto agora inclui suporte completo para Docker!

### Início Rápido com Docker

```bash
# Build e iniciar
docker-compose up --build

# Apenas iniciar
docker-compose up

# Ver logs
docker-compose logs -f

# Parar
docker-compose down
```

**Acessos:**
- LangGraph API: `http://localhost:2024`
- Deep-Agents-UI: `http://localhost:3000` (se configurado)

📚 **Guia completo**: [DOCKER.md](documentação/DOCKER.md)

## 🤝 Contribuindo

Sinta-se à vontade para expandir este projeto com:
- Novos exemplos de agentes
- Agentes especializados adicionais
- Ferramentas personalizadas adicionais
- Melhorias na documentação
- Casos de uso específicos

**Dica**: Veja [CRIANDO_AGENTES.md](documentação/CRIANDO_AGENTES.md) para aprender a criar novos agentes!

---

**Desenvolvido com ❤️ usando LangChain Deep Agents**
