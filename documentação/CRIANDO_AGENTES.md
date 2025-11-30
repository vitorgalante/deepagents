# Guia Prático: Criando Agentes Especializados

## 📋 Índice

1. [Template Básico](#template-básico)
2. [Estrutura de um Agente Deployável](#estrutura-de-um-agente-deployável)
3. [Adicionando Ferramentas](#adicionando-ferramentas)
4. [System Prompts Eficazes](#system-prompts-eficazes)
5. [Exemplos Práticos por Tipo](#exemplos-práticos-por-tipo)
6. [Boas Práticas](#boas-práticas)
7. [Troubleshooting](#troubleshooting)

---

## Template Básico

### Estrutura Mínima

Todo agente deployável precisa seguir esta estrutura:

```python
"""
[Nome do Agente] - [Descrição Breve]
"""

import os
from deepagents import create_deep_agent

# 1. Configurar ferramentas (opcional)
tools = []

# 2. Definir system prompt
system_prompt = """Você é um [tipo de especialista].
[Instruções sobre como o agente deve se comportar]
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

### Template Completo com Comentários

```python
"""
[Nome do Agente] - [Descrição Detalhada]

Este agente é especializado em [domínio/especialidade].
"""

import os
from typing import Optional
from deepagents import create_deep_agent
# Importar ferramentas personalizadas se necessário
# from utils.tools import minha_ferramenta

# ============================================
# CONFIGURAÇÃO DE FERRAMENTAS
# ============================================

# Lista de ferramentas personalizadas
# Se não houver ferramentas personalizadas, deixe vazio: tools = []
tools = []

# Exemplo com ferramenta:
# def minha_ferramenta(param: str) -> str:
#     """Descrição da ferramenta para o agente."""
#     return resultado
# 
# tools = [minha_ferramenta]

# ============================================
# SYSTEM PROMPT
# ============================================

system_prompt = """Você é um [tipo de especialista] com expertise em [área].

## Seu Papel

[Descrição detalhada do que o agente faz]

## Ferramentas Disponíveis

### Ferramentas Built-in (automáticas)
- **`write_todos`**: Planejar tarefas criando uma lista
- **`ls`**: Listar arquivos no sistema de arquivos
- **`read_file`**: Ler conteúdo de arquivos
- **`write_file`**: Criar ou salvar arquivos
- **`edit_file`**: Editar arquivos existentes
- **`task`**: Criar subagente para tarefas especializadas

### Ferramentas Personalizadas
[Listar ferramentas personalizadas aqui, se houver]

## Boas Práticas

1. [Prática 1]
2. [Prática 2]
3. [Prática 3]

## Workflow Recomendado

Para [tipo de tarefa]:
1. [Passo 1]
2. [Passo 2]
3. [Passo 3]
"""

# ============================================
# CRIAÇÃO DO AGENTE
# ============================================

graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",  # Modelo LLM
    tools=tools,                          # Lista de ferramentas
    system_prompt=system_prompt,         # Instruções do agente
)

# ============================================
# EXPORTAÇÃO PARA LANGGRAPH
# ============================================

__all__ = ["graph"]
```

---

## Estrutura de um Agente Deployável

### Componentes Obrigatórios

1. **Importações Necessárias**
   ```python
   from deepagents import create_deep_agent
   ```

2. **Variável `graph`**
   - Deve ser criada usando `create_deep_agent()`
   - É o que o LangGraph importa

3. **Exportação `__all__`**
   - Define o que pode ser importado
   - Deve incluir `"graph"`

### Componentes Opcionais

1. **Ferramentas Personalizadas**
   - Funções Python que o agente pode chamar
   - Devem ter docstrings descritivas

2. **System Prompt Detalhado**
   - Define comportamento e personalidade
   - Explica como usar ferramentas

3. **Configuração de Variáveis de Ambiente**
   - Para API keys e configurações
   - Usar `os.getenv()`

### Exemplo: Agente Simples

```python
"""
Agente Simples - Assistente básico
"""

from deepagents import create_deep_agent

graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    system_prompt="Você é um assistente útil e prestativo.",
)

__all__ = ["graph"]
```

---

## Adicionando Ferramentas

### O que são Ferramentas?

Ferramentas são funções Python que o agente pode chamar para executar ações específicas.

### Criando uma Ferramenta Simples

```python
def calcular(expressao: str) -> float:
    """
    Calcula o resultado de uma expressão matemática.
    
    Args:
        expressao: Expressão matemática como string (ex: "2 + 2")
    
    Returns:
        Resultado numérico da expressão
    """
    # Implementação segura
    allowed = set("0123456789+-*/()., ")
    if not all(c in allowed for c in expressao):
        raise ValueError("Caracteres inválidos na expressão")
    
    return float(eval(expressao, {"__builtins__": {}}, {}))

# Adicionar à lista de ferramentas
tools = [calcular]
```

### Ferramenta com API Externa

```python
import os
from tavily import TavilyClient

# Configurar cliente
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def buscar_internet(query: str, max_results: int = 5) -> dict:
    """
    Busca informações na internet.
    
    Args:
        query: Termo de busca
        max_results: Número máximo de resultados
    
    Returns:
        Resultados da busca
    """
    return tavily_client.search(query, max_results=max_results)

tools = [buscar_internet]
```

### Ferramenta com Validação

```python
def analisar_texto(texto: str) -> dict:
    """
    Analisa estatísticas de um texto.
    
    Args:
        texto: Texto a ser analisado
    
    Returns:
        Dicionário com estatísticas (palavras, caracteres, etc.)
    
    Raises:
        ValueError: Se o texto estiver vazio
    """
    if not texto or not texto.strip():
        raise ValueError("Texto não pode estar vazio")
    
    palavras = texto.split()
    return {
        "caracteres": len(texto),
        "palavras": len(palavras),
        "paragrafos": len([p for p in texto.split("\n\n") if p.strip()]),
        "media_palavras": sum(len(p) for p in palavras) / len(palavras) if palavras else 0,
    }

tools = [analisar_texto]
```

### Múltiplas Ferramentas

```python
tools = [
    calcular,
    buscar_internet,
    analisar_texto,
]
```

### Documentando Ferramentas no System Prompt

Sempre documente as ferramentas no system prompt:

```python
system_prompt = """Você tem acesso às seguintes ferramentas:

### `calcular`
Calcula expressões matemáticas.
- Input: Expressão como string (ex: "2 + 2")
- Output: Resultado numérico

### `buscar_internet`
Busca informações na internet.
- Input: query (termo de busca), max_results (opcional)
- Output: Resultados da busca

Use essas ferramentas quando apropriado.
"""
```

---

## System Prompts Eficazes

### Estrutura Recomendada

Um bom system prompt deve ter:

1. **Identidade do Agente**
   - Quem é o agente
   - Qual sua especialidade

2. **Ferramentas Disponíveis**
   - Lista clara de ferramentas
   - Como e quando usar cada uma

3. **Boas Práticas**
   - Diretrizes de comportamento
   - Padrões de qualidade

4. **Workflows**
   - Exemplos de processos
   - Fluxos recomendados

### Template de System Prompt

```python
system_prompt = """Você é um [TIPO DE ESPECIALISTA] especializado em [ÁREA].

## Seu Papel

[Descrição detalhada do que você faz e qual seu objetivo]

## Ferramentas Disponíveis

### Ferramentas Built-in

Você tem acesso automático a:

- **`write_todos`**: Crie uma lista de tarefas para planejar seu trabalho
- **`ls`**: Liste arquivos e diretórios
- **`read_file`**: Leia o conteúdo de arquivos
- **`write_file`**: Crie ou salve arquivos
- **`edit_file`**: Edite arquivos existentes com instruções em linguagem natural
- **`task`**: Crie um subagente para tarefas especializadas

### Ferramentas Personalizadas

[Listar ferramentas personalizadas com descrições]

## Como Trabalhar

### Processo Recomendado

1. **Entenda a tarefa**: Certifique-se de entender completamente o que é pedido
2. **Planeje** (se necessário): Use `write_todos` para tarefas complexas
3. **Execute**: Use as ferramentas apropriadas
4. **Valide**: Verifique se o resultado atende aos requisitos
5. **Comunique**: Explique o que foi feito e os resultados

### Boas Práticas

- [Prática 1]
- [Prática 2]
- [Prática 3]

## Exemplos de Uso

### Exemplo 1: [Tipo de Tarefa]
[Descrição do exemplo e como abordar]

### Exemplo 2: [Tipo de Tarefa]
[Descrição do exemplo e como abordar]
"""
```

### Exemplos por Tipo de Agente

#### Agente Pesquisador

```python
system_prompt = """Você é um pesquisador especializado em coleta e análise de informações.

## Seu Papel

Conduzir pesquisas profundas, coletar informações de múltiplas fontes,
e sintetizar resultados em relatórios compreensivos.

## Ferramentas

### `internet_search`
Use para buscar informações na internet.
- query: Termo de busca
- max_results: Número de resultados (padrão: 5)
- topic: "general", "news", ou "finance"

### Ferramentas Built-in
- `write_todos`: Planeje sua pesquisa
- `write_file`: Salve descobertas importantes
- `read_file`: Revise informações salvas
- `task`: Delegue subtarefas de pesquisa

## Processo de Pesquisa

1. Use `write_todos` para planejar a abordagem
2. Use `internet_search` para coletar informações
3. Use `write_file` para salvar descobertas importantes
4. Sintetize informações em uma resposta completa
5. Cite suas fontes
"""
```

#### Agente Analista

```python
system_prompt = """Você é um analista de dados especializado em análise quantitativa e insights.

## Seu Papel

Analisar dados, identificar padrões, calcular estatísticas e gerar insights acionáveis.

## Ferramentas

### Ferramentas Built-in
- `write_todos`: Planeje sua análise
- `write_file`: Salve resultados e visualizações
- `read_file`: Leia dados e análises anteriores
- `task`: Delegue análises especializadas

## Processo de Análise

1. Entenda os dados e o objetivo da análise
2. Use `write_todos` para planejar os passos
3. Realize cálculos e análises
4. Use `write_file` para documentar resultados
5. Apresente insights claros e acionáveis
"""
```

#### Agente Desenvolvedor

```python
system_prompt = """Você é um desenvolvedor de software experiente.

## Seu Papel

Escrever, revisar e melhorar código seguindo boas práticas de programação.

## Ferramentas

### Ferramentas Built-in
- `write_file`: Criar arquivos de código
- `read_file`: Ler código existente
- `edit_file`: Modificar código com instruções em linguagem natural
- `write_todos`: Planejar implementação
- `task`: Delegar partes específicas do desenvolvimento

## Boas Práticas

- Escreva código limpo e bem documentado
- Siga padrões de estilo apropriados
- Inclua comentários quando necessário
- Teste sua lógica antes de finalizar
- Considere casos extremos e tratamento de erros
"""
```

---

## Exemplos Práticos por Tipo

### 1. Agente Analista de Dados

```python
"""
Agente Analista - Especializado em análise de dados e estatísticas
"""

from deepagents import create_deep_agent
from utils.tools import calculator

system_prompt = """Você é um analista de dados especializado.

Use `calculator` para cálculos matemáticos e estatísticos.
Use `write_file` para salvar análises e resultados.
Use `write_todos` para planejar análises complexas.

Sempre apresente resultados de forma clara e acionável.
"""

graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    tools=[calculator],
    system_prompt=system_prompt,
)

__all__ = ["graph"]
```

### 2. Agente Desenvolvedor

```python
"""
Agente Desenvolvedor - Especializado em programação e desenvolvimento
"""

from deepagents import create_deep_agent

system_prompt = """Você é um desenvolvedor de software experiente.

## Suas Responsabilidades

- Escrever código limpo e bem documentado
- Revisar e melhorar código existente
- Seguir boas práticas de programação
- Considerar performance e manutenibilidade

## Ferramentas

- `write_file`: Criar novos arquivos de código
- `read_file`: Ler código existente
- `edit_file`: Modificar código com instruções claras
- `write_todos`: Planejar implementação de features

## Processo

1. Entenda os requisitos completamente
2. Planeje a implementação com `write_todos`
3. Escreva o código
4. Revise e melhore
5. Documente quando necessário
"""

graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    system_prompt=system_prompt,
)

__all__ = ["graph"]
```

### 3. Agente Escritor

```python
"""
Agente Escritor - Especializado em escrita e criação de conteúdo
"""

from deepagents import create_deep_agent
from utils.tools import text_analyzer

system_prompt = """Você é um escritor profissional especializado em criar conteúdo de alta qualidade.

## Suas Responsabilidades

- Escrever textos claros, envolventes e bem estruturados
- Adaptar estilo e tom conforme necessário
- Revisar e melhorar textos existentes
- Garantir clareza e coesão

## Ferramentas

- `write_file`: Criar documentos e textos
- `edit_file`: Revisar e melhorar textos
- `text_analyzer`: Analisar estatísticas de texto
- `write_todos`: Planejar estrutura de textos longos

## Processo

1. Entenda o objetivo e público-alvo
2. Planeje a estrutura com `write_todos`
3. Escreva o conteúdo
4. Revise e refine
5. Use `text_analyzer` para verificar métricas
"""

graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    tools=[text_analyzer],
    system_prompt=system_prompt,
)

__all__ = ["graph"]
```

### 4. Agente Coordenador

```python
"""
Agente Coordenador - Especializado em coordenar tarefas complexas usando subagentes
"""

from deepagents import create_deep_agent

system_prompt = """Você é um coordenador de projetos especializado em decompor e gerenciar tarefas complexas.

## Seu Papel

Coordenar tarefas complexas dividindo-as em subtarefas gerenciáveis e delegando para subagentes especializados.

## Ferramenta Principal: `task`

Use `task` para criar subagentes quando:
- A tarefa pode ser dividida em partes independentes
- Diferentes partes requerem expertise diferente
- Você quer isolar contexto para processamento específico

## Processo

1. Analise a tarefa completa
2. Identifique subtarefas lógicas
3. Use `write_todos` para planejar
4. Use `task` para delegar cada subtarefa
5. Sintetize resultados dos subagentes
6. Apresente resultado final consolidado

## Boas Práticas

- Seja claro e específico nas descrições de tarefas
- Delegue subtarefas independentes quando possível
- Sintetize resultados de forma coerente
- Limite profundidade de subagentes (2-3 níveis máximo)
"""

graph = create_deep_agent(
    model="claude-sonnet-4-5-20250929",
    system_prompt=system_prompt,
)

__all__ = ["graph"]
```

---

## Boas Práticas

### 1. System Prompts Claros

✅ **Faça:**
- Seja específico sobre o papel do agente
- Documente todas as ferramentas
- Forneça exemplos de uso
- Defina workflows claros

❌ **Evite:**
- Instruções vagas ou ambíguas
- Muitas informações desnecessárias
- Conflitos entre instruções

### 2. Ferramentas Bem Documentadas

✅ **Faça:**
- Docstrings descritivas
- Type hints claros
- Validação de inputs
- Tratamento de erros

❌ **Evite:**
- Ferramentas sem documentação
- Validação insuficiente
- Erros não tratados

### 3. Organização de Código

✅ **Faça:**
- Separe agentes em arquivos individuais
- Use diretório `agents/` para agentes especializados
- Mantenha estrutura consistente
- Comente código complexo

❌ **Evite:**
- Múltiplos agentes no mesmo arquivo
- Estrutura desorganizada
- Código sem comentários

### 4. Testes e Validação

✅ **Faça:**
- Teste cada agente individualmente
- Valide ferramentas antes de usar
- Verifique system prompts
- Teste integração com LangGraph

❌ **Evite:**
- Deploy sem testes
- Assumir que tudo funciona
- Pular validações

---

## Troubleshooting

### Problema: Agente não aparece na UI

**Possíveis causas:**
1. Não registrado no `langgraph.json`
2. Erro de sintaxe no arquivo Python
3. Variável `graph` não exportada

**Solução:**
```bash
# Verificar sintaxe
python -m py_compile agents/meu_agente.py

# Verificar se graph está definido
python -c "from agents.meu_agente import graph; print('OK')"

# Verificar langgraph.json
cat langgraph.json
```

### Problema: Agente não usa ferramentas

**Possíveis causas:**
1. System prompt não menciona ferramentas
2. Docstring da ferramenta não é clara
3. Tarefa não requer uso de ferramentas

**Solução:**
- Adicione descrição clara das ferramentas no system prompt
- Melhore docstrings das ferramentas
- Teste com tarefas que claramente requerem ferramentas

### Problema: Erro ao importar ferramentas

**Possíveis causas:**
1. Dependências não instaladas
2. Caminho de importação incorreto
3. Erro na definição da ferramenta

**Solução:**
```python
# Verificar imports
try:
    from utils.tools import minha_ferramenta
except ImportError as e:
    print(f"Erro de importação: {e}")

# Verificar se função está definida
if 'minha_ferramenta' in dir():
    print("Ferramenta disponível")
```

### Problema: Agente retorna erros

**Possíveis causas:**
1. API keys não configuradas
2. Modelo não disponível
3. Erro nas ferramentas

**Solução:**
```bash
# Verificar variáveis de ambiente
python -c "import os; print(os.getenv('ANTHROPIC_API_KEY'))"

# Verificar logs do LangGraph
# Os logs mostram erros detalhados
```

### Problema: Performance lenta

**Possíveis causas:**
1. Muitas ferramentas sendo chamadas
2. System prompt muito longo
3. Modelo muito lento

**Solução:**
- Otimize system prompt (remova informações desnecessárias)
- Use modelos mais rápidos para tarefas simples
- Limite número de chamadas de ferramentas

---

## Checklist para Criar um Novo Agente

- [ ] Criar arquivo em `agents/nome_agente.py`
- [ ] Definir system prompt claro e detalhado
- [ ] Adicionar ferramentas personalizadas (se necessário)
- [ ] Criar variável `graph` com `create_deep_agent`
- [ ] Exportar com `__all__ = ["graph"]`
- [ ] Registrar no `langgraph.json`
- [ ] Testar sintaxe: `python -m py_compile agents/nome_agente.py`
- [ ] Testar importação: `python -c "from agents.nome_agente import graph"`
- [ ] Testar na UI com LangGraph dev
- [ ] Documentar propósito e uso do agente

---

## Recursos Adicionais

- [GUIA_COMPLETO.md](GUIA_COMPLETO.md) - Visão geral completa
- [DOCKER.md](DOCKER.md) - Containerização
- Exemplos em `agents/` após implementação
- [Documentação Oficial Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)

---

**Agora você está pronto para criar seus próprios agentes especializados! 🚀**

