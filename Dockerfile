# Dockerfile para Deep Agents
# Use Python 3.11 como base
FROM python:3.11-slim

# Definir diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema (se necessário)
# RUN apt-get update && apt-get install -y \
#     curl \
#     && rm -rf /var/lib/apt/lists/*

# Copiar arquivo de dependências
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Instalar langgraph-cli se não estiver no requirements.txt
RUN pip install --no-cache-dir "langgraph-cli[inmem]>=0.1.0"

# Copiar código do projeto
COPY . .

# Expor porta do LangGraph (padrão: 2024)
EXPOSE 2024

# Comando para iniciar LangGraph
# Usar 0.0.0.0 para permitir acesso externo
CMD ["langgraph", "dev", "--host", "0.0.0.0", "--port", "2024"]

