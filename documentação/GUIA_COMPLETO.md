# Guia Completo: Deep Agents - Evoluindo e Expandindo seu Agente

## 📋 Índice

1. [Introdução](#introdução)
2. [Visão Geral do Projeto](#visão-geral-do-projeto)
3. [Arquitetura e Componentes](#arquitetura-e-componentes)
4. [Entendendo o Agente Atual (Research)](#entendendo-o-agente-atual-research)
5. [Agentes vs Subagentes: Entendendo a Diferença](#agentes-vs-subagentes-entendendo-a-diferença)
6. [Criando Novos Agentes Especializados](#criando-novos-agentes-especializados)
7. [Configurando Múltiplos Agentes no LangGraph](#configurando-múltiplos-agentes-no-langgraph)
8. [Integração com Deep-Agents-UI](#integração-com-deep-agents-ui)
9. [Containerização com Docker](#containerização-com-docker)
10. [Casos de Uso e Exemplos](#casos-de-uso-e-exemplos)

---

## Introdução

Este guia completo foi criado para ajudá-lo a entender, evoluir e expandir seu projeto de Deep Agents do LangChain. Você começou com um agente pesquisador (`research`), mas este guia mostrará como transformá-lo em um sistema completo com múltiplos agentes especializados.

### O que você aprenderá:

- Como funciona a arquitetura atual do seu projeto
- Como evoluir o agente pesquisador para diferentes tipos de agentes
- Como criar múltiplos agentes especializados organizados
- Como configurar tudo para funcionar com a deep-agents-ui
- Como containerizar tudo com Docker para deploy

---

## Visão Geral do Projeto

### O que são Deep Agents?

Deep Agents são agentes de IA avançados construídos sobre o LangGraph que possuem capacidades especiais:

- **📋 Planejamento**: Podem decompor tarefas complexas usando `write_todos`
- **💾 Gerenciamento de Contexto**: Têm acesso a um sistema de arquivos isolado
- **🤝 Delegação**: Podem criar subagentes para tarefas especializadas
- **🔧 Extensibilidade**: Suportam ferramentas personalizadas
- **🧠 Memória Persistente**: Mantêm estado entre conversas

### Estrutura Atual do Projeto

```
lang-chain-deep-agent/
├── agent.py              # Agente pesquisador atual (deployável)
├── langgraph.json        # Configuração do LangGraph
├── config.py             # Gerenciamento de configuração
├── requirements.txt      # Dependências Python
├── examples/             # Exemplos diversos
├── utils/                # Utilitários e ferramentas
├── docs/                 # Documentação técnica
├── deep-agents-ui/       # Interface web
└── documentação/         # Esta documentação completa
```

### Fluxo de Trabalho Atual

1. **Agente Python** (`agent.py`) - Define o agente pesquisador
2. **LangGraph Server** - Serve o agente via API REST
3. **Deep-Agents-UI** - Interface web para interagir com o agente

---

## Arquitetura e Componentes

### Componentes Principais

#### 1. **Agente Python** (`agent.py`)

O arquivo `agent.py` é o coração do seu sistema. Ele define:

```python
from deepagents import create_deep_agent

graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    tools=[...],  # Ferramentas personalizadas
    system_prompt="...",  # Instruções do agente
)
```

**Características importantes:**
- Deve exportar uma variável `graph` para o LangGraph
- Pode incluir ferramentas personalizadas
- Define o comportamento através do `system_prompt`
- Configura o modelo LLM a ser usado

#### 2. **LangGraph Configuration** (`langgraph.json`)

Este arquivo mapeia IDs de assistentes para os agentes Python:

```json
{
  "graphs": {
    "research": "./agent.py:graph"
  }
}
```

**Como funciona:**
- A chave `"research"` é o **Assistant ID** usado na UI
- O valor `"./agent.py:graph"` aponta para o agente Python
- Você pode adicionar múltiplos agentes aqui

#### 3. **Deep-Agents-UI**

Interface web que:
- Conecta-se ao servidor LangGraph
- Permite interagir com os agentes via chat
- Visualiza arquivos criados pelos agentes
- Oferece modo debug para execução passo a passo

### Fluxo de Execução

```
Usuário → Deep-Agents-UI → LangGraph Server → Agente Python → LLM
                                                      ↓
                                              Ferramentas + Sistema de Arquivos
```

---

## Entendendo o Agente Atual (Research)

Vamos analisar o agente pesquisador atual em detalhes:

### Estrutura do `agent.py`

```python
# 1. Importações
from deepagents import create_deep_agent
from tavily import TavilyClient

# 2. Configuração de Ferramentas
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
tools = [internet_search]  # Ferramenta personalizada

# 3. System Prompt
research_instructions = """..."""  # Instruções detalhadas

# 4. Criação do Agente
graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    tools=tools,
    system_prompt=research_instructions,
)
```

### Componentes do Agente Research

#### Ferramentas Disponíveis

1. **`internet_search`** (Personalizada)
   - Busca na internet usando Tavily
   - Parâmetros: query, max_results, topic, include_raw_content

2. **Ferramentas Built-in** (automáticas):
   - `write_todos` - Planejamento de tarefas
   - `ls` - Listar arquivos
   - `read_file` - Ler arquivos
   - `write_file` - Criar arquivos
   - `edit_file` - Editar arquivos
   - `task` - Criar subagentes

#### System Prompt

O `system_prompt` define:
- O papel do agente (pesquisador especializado)
- Como usar cada ferramenta
- Boas práticas e workflows
- Exemplos de uso

### Como o Agente Funciona

1. **Recebe uma pergunta** do usuário via UI
2. **Analisa a tarefa** e decide quais ferramentas usar
3. **Planeja a abordagem** (opcional, usando `write_todos`)
4. **Executa ações**:
   - Busca na internet
   - Salva informações em arquivos
   - Cria subagentes se necessário
5. **Sintetiza resultados** e retorna resposta

---

## Agentes vs Subagentes: Entendendo a Diferença

Esta é uma distinção crucial para entender como expandir seu sistema.

### Agentes Especializados (Múltiplos Agentes)

**O que são:**
- Agentes independentes, cada um com seu próprio arquivo Python
- Cada um tem seu próprio `system_prompt` e conjunto de ferramentas
- Registrados separadamente no `langgraph.json`
- Acessados individualmente pela UI através de diferentes Assistant IDs

**Exemplo:**
```json
{
  "graphs": {
    "research": "./agent.py:graph",        // Agente pesquisador
    "analyst": "./agents/analyst_agent.py:graph",  // Agente analista
    "code": "./agents/code_agent.py:graph"  // Agente desenvolvedor
  }
}
```

**Quando usar:**
- Diferentes domínios de expertise (pesquisa, análise, código)
- Diferentes ferramentas necessárias
- Usuário escolhe qual agente usar na UI

### Subagentes (Task Delegation)

**O que são:**
- Agentes criados dinamicamente pelo agente principal
- Usam a ferramenta `task` built-in
- Têm contexto isolado do agente pai
- Existem apenas durante a execução de uma tarefa específica

**Exemplo:**
```python
# O agente principal pode fazer:
task(
    description="Analise este conjunto de dados e crie um relatório",
    context="Dados: [dados aqui]"
)
```

**Quando usar:**
- Decompor tarefas complexas em subtarefas
- Isolar contexto para processamento especializado
- Executar trabalho paralelo

### Comparação

| Característica | Agentes Especializados | Subagentes |
|---------------|----------------------|------------|
| **Criação** | Estático (arquivo Python) | Dinâmico (via `task`) |
| **Acesso** | Via Assistant ID na UI | Automático pelo agente pai |
| **Contexto** | Isolado e persistente | Isolado, temporário |
| **Ferramentas** | Definidas no arquivo | Herda do agente pai |
| **Uso** | Escolha do usuário | Delegação automática |

### Estratégia Recomendada

**Use Agentes Especializados quando:**
- Você quer diferentes tipos de agentes (pesquisador, analista, desenvolvedor)
- O usuário deve escolher qual agente usar
- Cada agente tem ferramentas muito diferentes

**Use Subagentes quando:**
- O agente principal precisa delegar subtarefas
- Você quer isolar contexto para processamento específico
- A delegação é parte do workflow do agente

---

## Criando Novos Agentes Especializados

Agora vamos criar múltiplos agentes especializados. Veja o guia detalhado em [CRIANDO_AGENTES.md](CRIANDO_AGENTES.md) para templates e exemplos completos.

### Estrutura Básica de um Novo Agente

Cada agente especializado segue este padrão:

```python
"""
Agente Especializado - [Nome do Agente]
Descrição do que este agente faz.
"""

import os
from deepagents import create_deep_agent
# Importar ferramentas necessárias

# 1. Configurar ferramentas personalizadas (se houver)
tools = []

# 2. Definir system prompt especializado
system_prompt = """Você é um [tipo de especialista]...
[Instruções detalhadas sobre como o agente deve se comportar]
"""

# 3. Criar o agente
graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    tools=tools,
    system_prompt=system_prompt,
)

# 4. Exportar para LangGraph
__all__ = ["graph"]
```

### Exemplos de Agentes Especializados

#### 1. Agente Analista (`agents/analyst_agent.py`)

Especializado em análise de dados, estatísticas e insights.

**Características:**
- Foco em análise quantitativa
- System prompt orientado a dados
- Pode usar ferramentas de cálculo

#### 2. Agente Desenvolvedor (`agents/code_agent.py`)

Especializado em programação, código e desenvolvimento.

**Características:**
- Foco em escrever e revisar código
- System prompt orientado a boas práticas de programação
- Pode usar ferramentas de análise de código

#### 3. Agente Escritor (`agents/writer_agent.py`)

Especializado em escrita, redação e criação de conteúdo.

**Características:**
- Foco em qualidade de escrita
- System prompt orientado a estilo e clareza
- Pode usar ferramentas de análise de texto

#### 4. Agente Coordenador (`agents/coordinator_agent.py`)

Especializado em coordenar tarefas complexas usando subagentes.

**Características:**
- Foco em decomposição de tarefas
- System prompt orientado a coordenação
- Usa extensivamente a ferramenta `task` para subagentes

### Passos para Criar um Novo Agente

1. **Criar arquivo** em `agents/nome_agente.py`
2. **Definir ferramentas** específicas (se necessário)
3. **Escrever system prompt** detalhado
4. **Criar o graph** usando `create_deep_agent`
5. **Registrar no `langgraph.json`**
6. **Testar** via UI ou CLI

Veja exemplos completos em `agents/` após a implementação.

---

## Configurando Múltiplos Agentes no LangGraph

### Atualizando `langgraph.json`

Para ter múltiplos agentes disponíveis na UI, você precisa registrá-los:

```json
{
  "dependencies": ["."],
  "graphs": {
    "research": "./agent.py:graph",
    "analyst": "./agents/analyst_agent.py:graph",
    "code": "./agents/code_agent.py:graph",
    "writer": "./agents/writer_agent.py:graph",
    "coordinator": "./agents/coordinator_agent.py:graph"
  },
  "env": ".env",
  "python_version": "3.11"
}
```

### Como Funciona

- **Chave** (ex: `"research"`): É o **Assistant ID** usado na UI
- **Valor** (ex: `"./agent.py:graph"`): Caminho para o arquivo Python e variável exportada

### Usando na UI

1. Inicie o servidor LangGraph: `langgraph dev`
2. Abra a UI: `cd deep-agents-ui && yarn dev`
3. Na tela de configurações, você pode escolher qualquer Assistant ID:
   - `research` - Agente pesquisador
   - `analyst` - Agente analista
   - `code` - Agente desenvolvedor
   - `writer` - Agente escritor
   - `coordinator` - Agente coordenador

### Boas Práticas

- Use nomes descritivos e curtos para os Assistant IDs
- Mantenha a estrutura de diretórios organizada (`agents/` para agentes especializados)
- Documente cada agente no seu system prompt
- Teste cada agente individualmente antes de adicionar ao `langgraph.json`

---

## Integração com Deep-Agents-UI

### Configuração Básica

A deep-agents-ui se conecta ao servidor LangGraph através de:

1. **Deployment URL**: `http://127.0.0.1:2024` (local) ou URL do servidor
2. **Assistant ID**: O ID definido no `langgraph.json` (ex: `"research"`)

### Fluxo de Uso

1. **Iniciar LangGraph Server**:
   ```bash
   langgraph dev
   ```

2. **Iniciar UI** (em outro terminal):
   ```bash
   cd deep-agents-ui
   yarn dev
   ```

3. **Configurar na UI**:
   - Deployment URL: `http://127.0.0.1:2024`
   - Assistant ID: escolha um dos agentes (ex: `research`)
   - LangSmith API Key (opcional): para observabilidade

4. **Interagir**:
   - Chat com o agente
   - Ver arquivos criados
   - Usar modo debug

### Recursos da UI

#### Chat Interface
- Interface de chat intuitiva
- Histórico de conversas
- Respostas em tempo real

#### File System Viewer
- Visualiza arquivos criados pelo agente
- Clique para ver conteúdo
- Acompanha organização de informações

#### Debug Mode
- Execução passo a passo
- Ver cada decisão e ferramenta usada
- Re-executar etapas específicas

#### Settings
- Alterar configurações a qualquer momento
- Trocar entre diferentes agentes
- Configurar chaves de API

### Trocar Entre Agentes

Na UI, você pode trocar de agente a qualquer momento:

1. Clique no botão de Settings
2. Altere o **Assistant ID** para outro agente
3. Salve as configurações
4. Agora você está interagindo com o novo agente

### Variáveis de Ambiente

Você pode configurar via `.env` ou na UI:

```env
NEXT_PUBLIC_LANGSMITH_API_KEY=lsv2_pt_...
```

**Nota:** Configurações na UI têm precedência sobre variáveis de ambiente.

---

## Containerização com Docker

Para deploy em produção, você pode containerizar todo o sistema. Veja o guia completo em [DOCKER.md](DOCKER.md).

### Visão Geral

O setup Docker inclui:

1. **Dockerfile** - Para o serviço do agente Python
2. **docker-compose.yml** - Orquestra agente + UI
3. **.dockerignore** - Otimiza o build

### Estrutura Docker

```
├── Dockerfile              # Imagem do agente
├── docker-compose.yml      # Orquestração completa
└── .dockerignore          # Arquivos a ignorar
```

### Comandos Básicos

```bash
# Build e start
docker-compose up --build

# Apenas start
docker-compose up

# Stop
docker-compose down
```

### Variáveis de Ambiente

Configure no `docker-compose.yml` ou via `.env`:

```yaml
environment:
  - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
  - TAVILY_API_KEY=${TAVILY_API_KEY}
```

### Acessos

Após iniciar com Docker:

- **LangGraph API**: `http://localhost:2024`
- **Deep-Agents-UI**: `http://localhost:3000`

Veja [DOCKER.md](DOCKER.md) para detalhes completos.

---

## Casos de Uso e Exemplos

### Caso 1: Sistema de Agentes Especializados

**Cenário:** Você quer ter diferentes agentes para diferentes tarefas.

**Solução:**
- Criar agentes especializados em `agents/`
- Registrar todos no `langgraph.json`
- Usuário escolhe o agente apropriado na UI

**Exemplo:**
- Pesquisa: usar agente `research`
- Análise de dados: usar agente `analyst`
- Desenvolvimento: usar agente `code`

### Caso 2: Agente Coordenador com Subagentes

**Cenário:** Tarefa complexa que precisa de múltiplas especialidades.

**Solução:**
- Criar um agente coordenador
- Coordenador usa `task` para criar subagentes especializados
- Cada subagente trabalha em uma parte da tarefa

**Exemplo:**
```
Usuário: "Crie um relatório completo sobre IA"
↓
Coordenador:
  - Subagente 1: Pesquisa sobre IA
  - Subagente 2: Análise de dados
  - Subagente 3: Redação do relatório
↓
Coordenador sintetiza tudo
```

### Caso 3: Evolução do Agente Research

**Cenário:** Você quer evoluir o agente pesquisador atual.

**Opções:**

1. **Modificar o agente atual:**
   - Editar `agent.py`
   - Adicionar novas ferramentas
   - Melhorar o system prompt

2. **Criar variante:**
   - Criar `agents/research_v2.py`
   - Registrar como `research-v2` no `langgraph.json`
   - Manter o original para comparação

3. **Especializar:**
   - Criar `agents/news_research.py` para notícias
   - Criar `agents/academic_research.py` para pesquisa acadêmica

### Caso 4: Deploy em Produção

**Cenário:** Colocar o sistema em produção.

**Solução:**
- Usar Docker para containerização
- Configurar variáveis de ambiente seguras
- Usar Docker Compose para orquestração
- Configurar reverse proxy (nginx) se necessário

---

## Próximos Passos

Agora que você entendeu o sistema completo:

1. **Leia [CRIANDO_AGENTES.md](CRIANDO_AGENTES.md)** - Guia prático para criar agentes
2. **Leia [DOCKER.md](DOCKER.md)** - Guia de containerização
3. **Explore os exemplos** em `agents/`
4. **Experimente** criando seu próprio agente especializado
5. **Containerize** seu sistema para deploy

---

## Recursos Adicionais

- [Documentação Oficial Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)
- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [Deep Agents UI GitHub](https://github.com/langchain-ai/deepagents-ui)
- [LangSmith](https://docs.langchain.com/langsmith/home) - Observabilidade

---

**Desenvolvido com ❤️ para facilitar a evolução de seus Deep Agents**

