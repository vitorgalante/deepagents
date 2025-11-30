# Guia de Containerização: Docker para Deep Agents

## 📋 Índice

1. [Por que usar Docker?](#por-que-usar-docker)
2. [Dockerfile Explicado](#dockerfile-explicado)
3. [Docker Compose Setup](#docker-compose-setup)
4. [Variáveis de Ambiente](#variáveis-de-ambiente)
5. [Build e Execução](#build-e-execução)
6. [Deploy em Produção](#deploy-em-produção)
7. [Troubleshooting](#troubleshooting)

---

## Por que usar Docker?

### Benefícios

1. **Isolamento**: Ambiente consistente independente do sistema host
2. **Portabilidade**: Funciona igual em qualquer máquina com Docker
3. **Facilidade de Deploy**: Um comando para subir tudo
4. **Versionamento**: Controle de versões do ambiente
5. **Orquestração**: Gerencia múltiplos serviços (agente + UI)

### Quando Usar

- ✅ Deploy em produção
- ✅ Desenvolvimento em equipe
- ✅ Ambientes de teste consistentes
- ✅ CI/CD pipelines
- ✅ Servidores remotos

---

## Dockerfile Explicado

### Dockerfile para o Agente Python

```dockerfile
# Use Python 3.11 como base
FROM python:3.11-slim

# Definir diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema (se necessário)
# RUN apt-get update && apt-get install -y \
#     [dependências] \
#     && rm -rf /var/lib/apt/lists/*

# Copiar arquivo de dependências
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código do projeto
COPY . .

# Expor porta do LangGraph (padrão: 2024)
EXPOSE 2024

# Comando para iniciar LangGraph
CMD ["langgraph", "dev", "--host", "0.0.0.0", "--port", "2024"]
```

### Explicação Linha por Linha

```dockerfile
FROM python:3.11-slim
```
- Baseia a imagem em Python 3.11 (versão slim para imagem menor)

```dockerfile
WORKDIR /app
```
- Define `/app` como diretório de trabalho

```dockerfile
COPY requirements.txt .
```
- Copia arquivo de dependências

```dockerfile
RUN pip install --no-cache-dir -r requirements.txt
```
- Instala dependências Python
- `--no-cache-dir` reduz tamanho da imagem

```dockerfile
COPY . .
```
- Copia todo o código do projeto

```dockerfile
EXPOSE 2024
```
- Documenta que a porta 2024 será usada

```dockerfile
CMD ["langgraph", "dev", "--host", "0.0.0.0", "--port", "2024"]
```
- Comando padrão ao iniciar container
- `0.0.0.0` permite acesso externo

### Otimizações

#### Multi-stage Build (Opcional)

Para imagens menores:

```dockerfile
# Stage 1: Build
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Runtime
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
ENV PATH=/root/.local/bin:$PATH
EXPOSE 2024
CMD ["langgraph", "dev", "--host", "0.0.0.0", "--port", "2024"]
```

---

## Docker Compose Setup

### docker-compose.yml Completo

```yaml
version: '3.8'

services:
  # Serviço do Agente LangGraph
  agent:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: langchain-deep-agent
    ports:
      - "2024:2024"
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - TAVILY_API_KEY=${TAVILY_API_KEY}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - GOOGLE_API_KEY=${GOOGLE_API_KEY}
      - LANGSMITH_API_KEY=${LANGSMITH_API_KEY}
      - LANGSMITH_PROJECT=${LANGSMITH_PROJECT:-deep-agents-project}
    env_file:
      - .env
    volumes:
      # Montar código para desenvolvimento (opcional)
      - .:/app
      # Persistir dados do agente (opcional)
      - agent-data:/app/agent_filesystem
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:2024/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  # Serviço da UI
  ui:
    build:
      context: ./deep-agents-ui
      dockerfile: Dockerfile
    container_name: deep-agents-ui
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_LANGSMITH_API_KEY=${LANGSMITH_API_KEY:-}
    depends_on:
      - agent
    restart: unless-stopped

volumes:
  agent-data:
    driver: local
```

### Explicação dos Serviços

#### Serviço `agent`

- **build**: Constrói imagem do Dockerfile
- **ports**: Mapeia porta 2024 do container para host
- **environment**: Variáveis de ambiente do agente
- **env_file**: Carrega variáveis do `.env`
- **volumes**: 
  - Monta código para desenvolvimento
  - Persiste dados do agente
- **healthcheck**: Verifica se serviço está saudável

#### Serviço `ui`

- **build**: Constrói imagem da UI
- **ports**: Mapeia porta 3000
- **depends_on**: Garante que agent inicia primeiro

### Dockerfile para UI (deep-agents-ui/Dockerfile)

```dockerfile
FROM node:18-alpine

WORKDIR /app

# Copiar arquivos de dependências
COPY package.json yarn.lock ./

# Instalar dependências
RUN yarn install --frozen-lockfile

# Copiar código
COPY . .

# Build da aplicação
RUN yarn build

# Expor porta
EXPOSE 3000

# Iniciar servidor
CMD ["yarn", "start"]
```

---

## Variáveis de Ambiente

### Arquivo .env

Crie um arquivo `.env` na raiz do projeto:

```env
# API Keys (obrigatórias)
ANTHROPIC_API_KEY=sk-ant-...
TAVILY_API_KEY=tvly-...

# API Keys (opcionais)
OPENAI_API_KEY=sk-...
GOOGLE_API_KEY=...

# LangSmith (opcional)
LANGSMITH_API_KEY=lsv2_pt_...
LANGSMITH_PROJECT=deep-agents-project
```

### Segurança

⚠️ **IMPORTANTE**: Nunca commite o arquivo `.env`!

Adicione ao `.gitignore`:
```
.env
.env.local
```

### Usando Secrets no Docker Compose

Para produção, use Docker secrets:

```yaml
services:
  agent:
    secrets:
      - anthropic_api_key
      - tavily_api_key

secrets:
  anthropic_api_key:
    file: ./secrets/anthropic_api_key.txt
  tavily_api_key:
    file: ./secrets/tavily_api_key.txt
```

---

## Build e Execução

### Build da Imagem

```bash
# Build apenas do agente
docker build -t langchain-deep-agent .

# Build com Docker Compose
docker-compose build
```

### Executar com Docker Compose

```bash
# Iniciar todos os serviços
docker-compose up

# Iniciar em background
docker-compose up -d

# Ver logs
docker-compose logs -f

# Ver logs de um serviço específico
docker-compose logs -f agent
docker-compose logs -f ui
```

### Executar Apenas o Agente

```bash
# Build
docker build -t langchain-deep-agent .

# Run
docker run -p 2024:2024 \
  -e ANTHROPIC_API_KEY=sk-ant-... \
  -e TAVILY_API_KEY=tvly-... \
  langchain-deep-agent
```

### Comandos Úteis

```bash
# Parar serviços
docker-compose down

# Parar e remover volumes
docker-compose down -v

# Rebuild forçado
docker-compose build --no-cache

# Reiniciar um serviço
docker-compose restart agent

# Executar comando no container
docker-compose exec agent bash

# Ver status
docker-compose ps
```

---

## Deploy em Produção

### Preparação

1. **Configurar variáveis de ambiente**
   - Use secrets management
   - Não commite `.env`

2. **Otimizar imagens**
   - Use multi-stage builds
   - Remova dependências desnecessárias

3. **Configurar healthchecks**
   - Verificar se serviços estão saudáveis

4. **Configurar reverse proxy** (opcional)
   - Nginx ou Traefik
   - SSL/TLS

### Exemplo com Nginx

#### nginx.conf

```nginx
server {
    listen 80;
    server_name seu-dominio.com;

    # Proxy para LangGraph
    location /api/ {
        proxy_pass http://localhost:2024/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # Proxy para UI
    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Docker Compose para Produção

```yaml
version: '3.8'

services:
  agent:
    build: .
    restart: always
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      # ... outras variáveis
    env_file:
      - .env.production
    # Não montar volumes em produção
    # volumes:
    #   - .:/app

  ui:
    build: ./deep-agents-ui
    restart: always
    environment:
      - NEXT_PUBLIC_DEPLOYMENT_URL=https://seu-dominio.com/api
    depends_on:
      - agent

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - agent
      - ui
```

### Deploy em Cloud

#### AWS (ECS/Fargate)

1. Build e push para ECR
2. Criar task definition
3. Configurar secrets no Secrets Manager
4. Deploy service

#### Google Cloud (Cloud Run)

```bash
# Build
gcloud builds submit --tag gcr.io/seu-projeto/langchain-deep-agent

# Deploy
gcloud run deploy langchain-deep-agent \
  --image gcr.io/seu-projeto/langchain-deep-agent \
  --set-env-vars ANTHROPIC_API_KEY=...
```

#### Azure (Container Instances)

```bash
# Build e push
az acr build --registry seu-registry --image langchain-deep-agent .

# Deploy
az container create \
  --resource-group seu-rg \
  --name langchain-deep-agent \
  --image seu-registry.azurecr.io/langchain-deep-agent \
  --environment-variables ANTHROPIC_API_KEY=...
```

---

## Troubleshooting

### Problema: Container não inicia

**Verificar logs:**
```bash
docker-compose logs agent
```

**Possíveis causas:**
- Erro no Dockerfile
- Dependências faltando
- Porta já em uso

**Solução:**
```bash
# Verificar porta
lsof -i :2024

# Rebuild
docker-compose build --no-cache
docker-compose up
```

### Problema: Variáveis de ambiente não carregam

**Verificar:**
```bash
# Dentro do container
docker-compose exec agent env | grep ANTHROPIC
```

**Solução:**
- Verificar se `.env` existe
- Verificar sintaxe do `.env`
- Verificar se variáveis estão no `docker-compose.yml`

### Problema: UI não conecta ao agente

**Verificar:**
- URL do agente está correta
- Porta 2024 está exposta
- Serviços estão rodando

**Solução:**
```bash
# Verificar se agent está acessível
curl http://localhost:2024/health

# Verificar logs
docker-compose logs ui
```

### Problema: Imagem muito grande

**Otimizações:**
- Use `python:3.11-slim` ao invés de `python:3.11`
- Use multi-stage builds
- Adicione `.dockerignore`
- Remova cache do pip: `--no-cache-dir`

### Problema: Dados não persistem

**Solução:**
- Use volumes nomeados
- Configure volumes no `docker-compose.yml`
- Verifique permissões

---

## .dockerignore

Crie um arquivo `.dockerignore` para otimizar builds:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
*.egg-info/
dist/
build/

# Virtual environments
.venv/
venv/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Git
.git/
.gitignore

# Documentação
documentação/
docs/
*.md

# UI (se build separado)
deep-agents-ui/node_modules/
deep-agents-ui/.next/

# Outros
.env
.env.local
*.log
.DS_Store
```

---

## Checklist de Deploy

- [ ] Dockerfile criado e testado
- [ ] docker-compose.yml configurado
- [ ] .dockerignore configurado
- [ ] Variáveis de ambiente configuradas
- [ ] .env não está no git
- [ ] Build funciona localmente
- [ ] Serviços iniciam corretamente
- [ ] Healthchecks configurados
- [ ] Logs estão acessíveis
- [ ] Volumes configurados (se necessário)
- [ ] Reverse proxy configurado (produção)
- [ ] SSL/TLS configurado (produção)
- [ ] Secrets management configurado (produção)

---

## Recursos Adicionais

- [GUIA_COMPLETO.md](GUIA_COMPLETO.md) - Visão geral
- [CRIANDO_AGENTES.md](CRIANDO_AGENTES.md) - Criar agentes
- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)

---

**Agora você está pronto para containerizar seu sistema! 🐳**

