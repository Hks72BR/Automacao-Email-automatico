# 🎂 Sistema Automatizado de E-mails de Aniversário

## 🚀 Opções de Automação

### 1️⃣ **GitHub Actions (Recomendado)** ⭐

**Vantagens:**
- ✅ Gratuito para repositórios públicos
- ✅ Roda na nuvem (não precisa de servidor próprio)
- ✅ Fácil de configurar
- ✅ Logs detalhados de cada execução

**Como configurar:**

1. **Crie um repositório no GitHub** e faça upload dos arquivos

2. **Configure os Secrets** (Settings → Secrets and variables → Actions):
   - `SMTP_SERVER` = `smtp.gmail.com`
   - `SMTP_PORT` = `587`
   - `EMAIL_SENDER` = seu e-mail
   - `EMAIL_PASSWORD` = sua senha de app

3. **O workflow já está configurado** em `.github/workflows/enviar_emails_diario.yml`
   - Executa todos os dias às 8h UTC (5h Brasília)
   - Ajuste o horário editando o cron: `'0 11 * * *'` (8h Brasília)

4. **Teste manualmente**: Actions → Enviar E-mails de Aniversário → Run workflow

**Ajustar horário:**
```yaml
schedule:
  - cron: '0 11 * * *'  # 11h UTC = 8h Brasília (UTC-3)
```

---

### 2️⃣ **Windows Task Scheduler** (Local)

**Vantagens:**
- ✅ Roda no seu computador
- ✅ Sem custos
- ✅ Controle total

**Como configurar:**

1. Abra o **Agendador de Tarefas** (Task Scheduler)

2. Crie uma nova tarefa:
   - **Nome**: Enviar E-mails Aniversário
   - **Gatilho**: Diariamente às 8h
   - **Ação**: Iniciar um programa
     - **Programa**: `py`
     - **Argumentos**: `enviar_emails_automatico.py`
     - **Iniciar em**: `C:\Users\higor\Desktop\feliz aniversario`

3. Configure variáveis de ambiente (criar arquivo `.env`):

```bash
# Windows: criar arquivo set_env.bat
set SMTP_SERVER=smtp.gmail.com
set SMTP_PORT=587
set EMAIL_SENDER=seu-email@gmail.com
set EMAIL_PASSWORD=sua-senha-app
py enviar_emails_automatico.py
```

---

### 3️⃣ **PythonAnywhere** (Nuvem Gratuita)

**Vantagens:**
- ✅ Gratuito até 1 tarefa agendada
- ✅ Não precisa deixar PC ligado
- ✅ Interface web

**Como configurar:**

1. Crie conta em https://www.pythonanywhere.com (gratuita)

2. Faça upload dos arquivos (Files → Upload)

3. Configure variáveis de ambiente (Bash console):
```bash
export SMTP_SERVER=smtp.gmail.com
export SMTP_PORT=587
export EMAIL_SENDER=seu-email@gmail.com
export EMAIL_PASSWORD=sua-senha-app
```

4. Agende a tarefa (Tasks):
   - **Time**: 08:00 UTC
   - **Command**: `python3 /home/seu-usuario/enviar_emails_automatico.py`

---

### 4️⃣ **Google Cloud Functions** (Serverless)

**Vantagens:**
- ✅ Escalável
- ✅ Gratuito até 2 milhões de invocações/mês
- ✅ Profissional

**Como configurar:**

1. Ative o Google Cloud Functions

2. Crie uma função com trigger agendado (Cloud Scheduler)

3. Configure variáveis de ambiente

4. Deploy do código

---

### 5️⃣ **Render / Railway** (Cron Jobs)

**Vantagens:**
- ✅ Fácil deploy via Git
- ✅ Gratuito com limitações
- ✅ Dashboard moderno

**Como configurar:**

1. Conecte seu repositório GitHub

2. Configure como "Cron Job"

3. Defina schedule: `0 8 * * *`

---

## 📊 Comparação Rápida

| Opção | Custo | Dificuldade | Melhor Para |
|-------|-------|-------------|-------------|
| **GitHub Actions** | Grátis | ⭐⭐ Fácil | Projetos pessoais |
| **Windows Task Scheduler** | Grátis | ⭐ Muito Fácil | PC sempre ligado |
| **PythonAnywhere** | Grátis | ⭐⭐ Fácil | Sem servidor próprio |
| **Google Cloud** | Grátis* | ⭐⭐⭐ Médio | Projetos profissionais |
| **Render/Railway** | Grátis* | ⭐⭐ Fácil | Deploy moderno |

---

## 🎯 Recomendação

Para o seu caso, recomendo **GitHub Actions** porque:

1. ✅ É grátis e confiável
2. ✅ Você já mencionou que vai usar
3. ✅ Mantém histórico de execuções
4. ✅ Fácil de testar e debugar
5. ✅ Não precisa servidor ou PC ligado

---

## 🧪 Testar Localmente

Antes de automatizar, teste:

```bash
# Ver aniversariantes de hoje (sem enviar)
py enviar_emails.py

# Enviar para todos (teste)
py enviar_emails.py --todos

# Modo automático (sem confirmação)
py enviar_emails_automatico.py
```

---

## 📝 Checklist Final

- [ ] Configurar secrets no GitHub
- [ ] Testar workflow manualmente
- [ ] Verificar horário (UTC vs Brasília)
- [ ] Monitorar primeira execução
- [ ] Verificar relatórios salvos
- [ ] Configurar notificações de falha

---

## 🔧 Dicas

1. **Horários UTC**: GitHub Actions usa UTC, então:
   - 8h Brasília = 11h UTC
   - 9h Brasília = 12h UTC

2. **Teste primeiro**: Execute manualmente no Actions antes de confiar no cron

3. **Logs**: Salve os relatórios JSON para auditoria

4. **Backup**: Mantenha o PDF no repositório atualizado
