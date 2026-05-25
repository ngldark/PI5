FROM python:3.11-slim

# Instala o rsync e dependências do sistema
RUN apt-get update && apt-get install -y rsync && apt-get clean

# Configura o diretório de trabalho
WORKDIR /app

# Instala a biblioteca do AWS SDK para Python
RUN pip install --no-cache-dir boto3 pandas

# Copia o script de ingestão
COPY edge_ingestion.py .

CMD ["python", "edge_ingestion.py"]