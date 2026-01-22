FROM python:3.11-slim

WORKDIR /app

# Instala dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia arquivos do projeto
COPY enviar_emails.py .
COPY enviar_emails_automatico.py .
COPY "Lista de Membros.pdf" .

# Variáveis de ambiente (sobrescrever ao executar)
ENV SMTP_SERVER=smtp.gmail.com
ENV SMTP_PORT=587
ENV EMAIL_SENDER=""
ENV EMAIL_PASSWORD=""

# Executa o script
CMD ["python", "enviar_emails_automatico.py"]
