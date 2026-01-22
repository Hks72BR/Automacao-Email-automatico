# 🎂 Sistema de E-mails de Aniversário - Guia Completo

## ✅ O que foi implementado

### 1. **Filtro Automático de Aniversariantes**
- ✅ Script analisa a data de nascimento
- ✅ Compara com a data atual (dia e mês)
- ✅ Envia e-mail SOMENTE para quem faz aniversário hoje
- ✅ Calcula automaticamente a idade de cada pessoa

### 2. **Extração Inteligente do PDF**
- ✅ Extrai **Nome** (primeira coluna)
- ✅ Extrai **Data de Nascimento** (coluna específica)
- ✅ Extrai **E-mail** (coluna de e-mail)
- ✅ Total: 246 contatos identificados

### 3. **E-mails Personalizados**
- ✅ Usa o nome da pessoa: "Olá **Carlos Roberto**"
- ✅ Mostra a idade: "Parabéns pelos seus **44 anos**!"
- ✅ Design responsivo e bonito em HTML

### 4. **Automação Completa**
- ✅ Modo manual com confirmação
- ✅ Modo automático sem confirmação
- ✅ GitHub Actions configurado
- ✅ Windows Task Scheduler compatível
- ✅ Docker pronto para usar

---

## 🚀 Como Usar

### **Opção 1: Execução Manual**

```bash
# Envia apenas para aniversariantes de HOJE
py enviar_emails.py

# Resultado:
# 📅 Data de hoje: 21/01/2026
# 🎂 Aniversariantes encontrados: 3
# 
# 🎉 ANIVERSARIANTES DE HOJE:
#   • Andrade, Robert Geovane Martin de - 16 anos
#   • Barros, Sofia Silva - 20 anos
#   • (nome) - (idade) anos
```

### **Opção 2: Enviar para Todos (Teste)**

```bash
# Ignora filtro de data e envia para todos
py enviar_emails.py --todos
```

### **Opção 3: Modo Automático (para cron/schedule)**

```bash
# Executa SEM pedir confirmação
# Ideal para GitHub Actions, Task Scheduler, etc
py enviar_emails_automatico.py
```

---

## 🤖 Configurar Automação (GitHub Actions)

### Passo a Passo Completo:

#### 1️⃣ **Criar Repositório no GitHub**

```bash
# No terminal, na pasta do projeto:
git init
git add .
git commit -m "Sistema de e-mails de aniversário"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/birthday-emails.git
git push -u origin main
```

#### 2️⃣ **Configurar Secrets**

No GitHub, vá em:
- **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

Adicione 4 secrets:

| Nome | Valor |
|------|-------|
| `SMTP_SERVER` | `smtp.gmail.com` |
| `SMTP_PORT` | `587` |
| `EMAIL_SENDER` | `seu-email@gmail.com` |
| `EMAIL_PASSWORD` | `xxxx xxxx xxxx xxxx` (senha de app) |

#### 3️⃣ **Testar Manualmente**

- Vá em **Actions**
- Selecione **"Enviar E-mails de Aniversário"**
- Clique em **"Run workflow"**
- Veja os logs em tempo real!

#### 4️⃣ **Ajustar Horário (Opcional)**

Edite `.github/workflows/enviar_emails_diario.yml`:

```yaml
schedule:
  - cron: '0 11 * * *'  # 11h UTC = 8h Brasília (UTC-3)
```

**Horários UTC para Brasília:**
- 5h Brasília = `'0 8 * * *'`
- 8h Brasília = `'0 11 * * *'`
- 12h Brasília = `'0 15 * * *'`

#### 5️⃣ **Monitorar Execuções**

- Acesse **Actions** no GitHub
- Veja histórico de todas as execuções
- Baixe relatórios JSON gerados

---

## 🪟 Configurar Automação (Windows Task Scheduler)

### Passo a Passo:

1. **Abra o Agendador de Tarefas** (Task Scheduler)
   - Pressione `Win + R`, digite `taskschd.msc`

2. **Crie uma Nova Tarefa**
   - Clique em "Criar Tarefa Básica"
   - Nome: `Enviar E-mails Aniversário`

3. **Configure o Gatilho**
   - Diariamente
   - Horário: `08:00`
   - Recorrência: Todo dia

4. **Configure a Ação**
   - Ação: Iniciar um programa
   - Programa/script: `C:\Users\higor\Desktop\feliz aniversario\executar_diariamente.bat`

5. **Edite o arquivo `executar_diariamente.bat`**
   - Adicione suas credenciais (EMAIL_SENDER e EMAIL_PASSWORD)

6. **Teste**
   - Clique com botão direito na tarefa → "Executar"
   - Verifique os logs em `log_execucoes.txt`

---

## 📊 Estrutura de Arquivos

```
feliz aniversario/
├── enviar_emails.py              # Script principal (modo manual)
├── enviar_emails_automatico.py   # Script para automação
├── Lista de Membros.pdf          # PDF com dados dos membros
├── requirements.txt              # Dependências Python
├── README.md                     # Documentação principal
├── AUTOMACAO.md                  # Guia de automação detalhado
├── .gitignore                    # Arquivos ignorados pelo Git
├── executar_diariamente.bat      # Script para Windows Task Scheduler
├── Dockerfile                    # Para containerização
├── docker-compose.yml            # Orquestração Docker
└── .github/
    └── workflows/
        └── enviar_emails_diario.yml  # GitHub Actions workflow
```

---

## 🔍 Como Funciona o Filtro

```python
# 1. Lê todos os membros do PDF
membros = sender.extrair_emails_pdf(PDF_PATH)  # 246 pessoas

# 2. Filtra apenas aniversariantes de HOJE
hoje = datetime.now()  # 21/01/2026
aniversariantes = sender.filtrar_aniversariantes_do_dia(membros)

# 3. Para cada membro:
#    - Extrai data de nascimento: "22 Jan 2010"
#    - Compara dia e mês com hoje
#    - Se bater → adiciona à lista
#    - Calcula idade: 2026 - 2010 = 16 anos

# 4. Envia e-mail apenas para aniversariantes
sender.enviar_emails(aniversariantes, ASSUNTO, CORPO_EMAIL)
```

---

## 💡 Exemplos de Uso

### Teste Local (Ver quem faz aniversário hoje):

```bash
py enviar_emails.py
```

Saída esperada:
```
============================================================
📧 SISTEMA DE ENVIO DE E-MAILS
============================================================

📄 Lendo arquivo: Lista de Membros.pdf
✓ Extraídos 246 contatos do PDF
  • Com nome, data de nascimento e e-mail

📅 Data de hoje: 21/01/2026
🎂 Aniversariantes encontrados: 2

🎉 ANIVERSARIANTES DE HOJE:
  • Andrade, Robert Geovane Martin de - 16 anos
  • (outro nome) - (idade) anos

⚠️  Você está prestes a enviar 2 e-mails.
Deseja continuar? (s/n):
```

### Automação (sem confirmação):

```bash
py enviar_emails_automatico.py
```

Saída esperada:
```
============================================================
📧 SISTEMA AUTOMÁTICO DE E-MAILS DE ANIVERSÁRIO
============================================================

📄 Lendo arquivo: Lista de Membros.pdf
✓ Extraídos 246 contatos do PDF

📅 Data de hoje: 21/01/2026
🎂 Aniversariantes encontrados: 0

✅ Nenhum aniversariante hoje. Nada a fazer!
💾 Relatório salvo em: relatorio_emails_20260121_080000.json
```

---

## 📈 Monitoramento

### Relatórios JSON

Cada execução gera um arquivo `relatorio_emails_YYYYMMDD_HHMMSS.json`:

```json
{
  "enviados": [
    {
      "nome": "Almeida, Carlos Roberto",
      "email": "carlosrobertocr73037@gmail.com",
      "data_nascimento": "26 Jul 1982",
      "timestamp": "2026-01-21T08:00:15.123456"
    }
  ],
  "falhados": [],
  "total": 1
}
```

### Logs do GitHub Actions

- Vá em **Actions** no seu repositório
- Clique em uma execução
- Veja logs detalhados
- Baixe artefatos (relatórios JSON)

---

## 🎯 Checklist Final

- [ ] Configurar credenciais (e-mail + senha de app)
- [ ] Testar localmente com `py enviar_emails.py`
- [ ] Fazer upload para GitHub
- [ ] Configurar Secrets no GitHub
- [ ] Testar workflow manualmente no Actions
- [ ] Verificar primeiro envio automático
- [ ] Monitorar por 1 semana
- [ ] Ajustar horário se necessário

---

## 🆘 Troubleshooting

### "Nenhum aniversariante hoje"
✅ Normal! Significa que ninguém faz aniversário hoje.

### "Username and Password not accepted"
❌ Senha de app incorreta. Crie uma nova em: https://myaccount.google.com/apppasswords

### "Secrets not configured"
❌ Configure os 4 secrets no GitHub (SMTP_SERVER, SMTP_PORT, EMAIL_SENDER, EMAIL_PASSWORD)

### Horário errado
⚠️ Lembre-se: GitHub Actions usa UTC. 8h Brasília = 11h UTC.

---

## 🎉 Pronto!

Seu sistema está completo e pronto para uso! 🚀

- ✅ Envia e-mails automaticamente todos os dias
- ✅ Apenas para quem faz aniversário
- ✅ Com nome e idade personalizados
- ✅ Relatórios de cada execução
- ✅ Totalmente gratuito (GitHub Actions)
