# Sistema de Envio de E-mails de Aniversário

Este script envia e-mails personalizados para aniversariantes do dia, extraindo dados de um PDF e gerando relatórios detalhados.

## ✨ Funcionalidades

- 🎂 **Filtro automático** de aniversariantes do dia
- 📧 **E-mails personalizados** com nome e idade
- 📊 **Relatórios detalhados** em JSON
- 🤖 **Execução automática** via GitHub Actions, Windows Task Scheduler ou outros
- 📅 **Extração de dados** do PDF (Nome, Data de Nascimento, E-mail)

## 📋 Requisitos

- Python 3.7 ou superior
- Conta de e-mail (Gmail recomendado)

## 🚀 Instalação

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

## ⚙️ Configuração

### Para Gmail:

1. **Ative a verificação em duas etapas** na sua conta Google
2. **Crie uma senha de app**:
   - Acesse: https://myaccount.google.com/apppasswords
   - Selecione "App: E-mail" e "Dispositivo: Outro"
   - Copie a senha de 16 caracteres gerada

3. **Edite o arquivo `enviar_emails.py`** e configure:
```python
CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'email_sender': 'seu-email@gmail.com',  # Seu e-mail aqui
    'password': 'xxxx xxxx xxxx xxxx',  # Senha de app aqui (sem espaços)
}
```

### Para Outlook/Hotmail:

```python
CONFIG = {
    'smtp_server': 'smtp-mail.outlook.com',
    'smtp_port': 587,
    'email_sender': 'seu-email@outlook.com',
    'password': 'sua-senha',
}
```

## 📧 Uso

### Modo Manual (com confirmação):

```bash
# Envia apenas para aniversariantes de hoje
py enviar_emails.py

# Envia para todos (ignora filtro de data)
py enviar_emails.py --todos
```

### Modo Automático (sem confirmação):

```bash
# Para usar em automações (cron, GitHub Actions, etc)
py enviar_emails_automatico.py
```

## 🤖 Automação

Veja [AUTOMACAO.md](AUTOMACAO.md) para instruções detalhadas de como configurar:

- ⭐ **GitHub Actions** (Recomendado - Grátis)
- 🪟 **Windows Task Scheduler** (Local)
- ☁️ **PythonAnywhere** (Cloud Grátis)
- 🚀 **Google Cloud Functions**
- 🐳 **Docker + Cron**

**Exemplo rápido - GitHub Actions:**

1. Faça upload do projeto para GitHub
2. Configure Secrets (EMAIL_SENDER, EMAIL_PASSWORD)
3. O workflow já está em `.github/workflows/enviar_emails_diario.yml`
4. Executa automaticamente todo dia às 8h!

## 📧 Personalização do E-mail

No arquivo `enviar_emails.py`, você pode personalizar:

- **ASSUNTO**: O assunto do e-mail
- **CORPO_EMAIL**: O conteúdo HTML do e-mail
  - Use `{nome}` onde quiser inserir o nome do destinatário

## ▶️ Como Usar

1. Certifique-se de que `Lista de Membros.pdf` está na mesma pasta
2. Execute o script:
```bash
python enviar_emails.py
```

3. Confirme o envio quando solicitado
4. Aguarde o processamento

## 📊 Relatório

O script gera:

1. **Relatório na tela** com status de cada envio
2. **Arquivo JSON** com detalhes completos:
   - E-mails enviados com sucesso
   - E-mails que falharam (com motivo do erro)
   - Timestamps de cada operação

Exemplo de relatório:
```
📊 RELATÓRIO DE ENVIO DE E-MAILS
============================================================
Total de e-mails: 50
✓ Enviados com sucesso: 48
✗ Falhados: 2
Taxa de sucesso: 96.0%
```

## ❗ Solução de Problemas

### Erro de autenticação (Gmail)
- Verifique se está usando senha de app (não a senha normal)
- Confirme que a verificação em duas etapas está ativa

### Erro "Relay access denied"
- Verifique se o servidor SMTP está correto
- Confirme suas credenciais

### Nenhum e-mail encontrado no PDF
- Verifique se o PDF contém e-mails no formato válido
- O PDF deve ter e-mails como: exemplo@email.com

## 🔒 Segurança

⚠️ **IMPORTANTE**: 
- Nunca compartilhe o arquivo com suas credenciais
- Adicione credenciais ao `.gitignore` se usar controle de versão
- Use senhas de app em vez de senha principal

## 📝 Estrutura do JSON de Relatório

```json
{
  "enviados": [
    {
      "nome": "João Silva",
      "email": "joao@email.com",
      "timestamp": "2026-01-21T10:30:00"
    }
  ],
  "falhados": [
    {
      "nome": "Maria Santos",
      "email": "maria@email.com",
      "erro": "Descrição do erro",
      "timestamp": "2026-01-21T10:30:05"
    }
  ],
  "total": 2
}
```
