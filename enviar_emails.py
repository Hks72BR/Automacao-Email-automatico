import smtplib
import PyPDF2
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json

class EmailSender:
    def __init__(self, smtp_server, smtp_port, email_sender, password):
        """
        Inicializa o cliente de e-mail
        
        Args:
            smtp_server: Servidor SMTP (ex: smtp.gmail.com)
            smtp_port: Porta SMTP (ex: 587 para TLS)
            email_sender: Seu e-mail
            password: Senha do e-mail ou senha de aplicativo
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.email_sender = email_sender
        self.password = password
        self.resultados = {
            'enviados': [],
            'falhados': [],
            'total': 0
        }
    
    def filtrar_aniversariantes_do_dia(self, membros, data_referencia=None):
        """
        Filtra apenas os membros que fazem aniversário na data especificada
        
        Args:
            membros: Lista de dicionários com 'nome', 'data_nascimento' e 'email'
            data_referencia: Data para comparar (datetime). Se None, usa hoje
            
        Returns:
            Lista filtrada com aniversariantes do dia
        """
        if data_referencia is None:
            data_referencia = datetime.now()
        
        aniversariantes = []
        
        for membro in membros:
            data_nasc_str = membro.get('data_nascimento', '')
            
            if not data_nasc_str or data_nasc_str == 'Não informada':
                continue
            
            try:
                # Parse da data (formato: DD Mon YYYY, ex: 26 Jul 1982)
                data_nasc = datetime.strptime(data_nasc_str, '%d %b %Y')
                
                # Compara dia e mês (ignora ano)
                if data_nasc.day == data_referencia.day and data_nasc.month == data_referencia.month:
                    # Calcula a idade
                    idade = data_referencia.year - data_nasc.year
                    if (data_referencia.month, data_referencia.day) < (data_nasc.month, data_nasc.day):
                        idade -= 1
                    
                    membro['idade_atual'] = idade
                    aniversariantes.append(membro)
                    
            except ValueError:
                # Se não conseguir fazer parse, ignora
                continue
        
        return aniversariantes
    
    def extrair_emails_pdf(self, pdf_path):
        """
        Extrai Nome, Data de Nascimento e E-mail do PDF estruturado
        
        Args:
            pdf_path: Caminho para o arquivo PDF
            
        Returns:
            Lista de dicionários com informações dos membros
        """
        membros = []
        
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Extrai texto de todas as páginas
                for page in pdf_reader.pages:
                    texto = page.extract_text()
                    linhas = texto.split('\n')
                    
                    i = 0
                    while i < len(linhas):
                        linha = linhas[i].strip()
                        
                        # Ignora cabeçalhos e linhas vazias
                        if not linha or linha.startswith('Nome') or linha.startswith('Sexo'):
                            i += 1
                            continue
                        
                        # Procura por linhas que começam com nome (geralmente sobrenome, nome)
                        # Formato: "Sobrenome, Nome" seguido por sexo (M/F), idade, data, telefone, email
                        if ',' in linha and len(linha) > 5:
                            nome_completo = linha
                            
                            # Procura dados nas próximas linhas
                            sexo = ''
                            idade = ''
                            data_nascimento = ''
                            telefone = ''
                            email = ''
                            
                            # Percorre as próximas linhas buscando os dados
                            j = i + 1
                            dados_linha = []
                            
                            # Algumas vezes os dados vêm na mesma linha ou nas próximas
                            # Vamos pegar os próximos campos
                            for k in range(j, min(j + 10, len(linhas))):
                                campo = linhas[k].strip()
                                if not campo:
                                    continue
                                    
                                # Se encontrou outro nome (tem vírgula e é longo), para
                                if ',' in campo and len(campo) > 20 and not '@' in campo:
                                    break
                                
                                dados_linha.append(campo)
                            
                            # Junta todos os dados para processar
                            texto_dados = ' '.join(dados_linha)
                            
                            # Extrai e-mail (se existir)
                            email_match = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', texto_dados)
                            if email_match:
                                email = email_match.group()
                            
                            # Extrai data de nascimento (formato: DD MMM YYYY ou DD Mon YYYY)
                            data_match = re.search(r'\b\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}\b', texto_dados)
                            if data_match:
                                data_nascimento = data_match.group()
                            
                            # Se tem e-mail, adiciona à lista
                            if email:
                                # Limpa o nome (remove espaços extras)
                                nome_limpo = ' '.join(nome_completo.split())
                                
                                membros.append({
                                    'nome': nome_limpo,
                                    'data_nascimento': data_nascimento if data_nascimento else 'Não informada',
                                    'email': email
                                })
                        
                        i += 1
                
                print(f"✓ Extraídos {len(membros)} contatos do PDF")
                print(f"  • Com nome, data de nascimento e e-mail")
                
        except Exception as e:
            print(f"✗ Erro ao ler PDF: {e}")
            import traceback
            traceback.print_exc()
            
        return membros
    
    def criar_mensagem(self, destinatario_nome, destinatario_email, assunto, corpo, idade=None):
        """
        Cria uma mensagem de e-mail
        
        Args:
            destinatario_nome: Nome do destinatário
            destinatario_email: E-mail do destinatário
            assunto: Assunto do e-mail
            corpo: Corpo do e-mail (pode conter HTML)
            idade: Idade do aniversariante (opcional)
            
        Returns:
            Objeto MIMEMultipart
        """
        mensagem = MIMEMultipart('alternative')
        mensagem['From'] = self.email_sender
        mensagem['To'] = destinatario_email
        mensagem['Subject'] = assunto
        
        # Personaliza o corpo com o nome e idade
        corpo_personalizado = corpo.replace('{nome}', destinatario_nome)
        if idade is not None:
            corpo_personalizado = corpo_personalizado.replace('{idade}', str(idade))
        
        # Adiciona versão HTML
        html_part = MIMEText(corpo_personalizado, 'html')
        mensagem.attach(html_part)
        
        return mensagem
    
    def enviar_emails(self, membros, assunto, corpo):
        """
        Envia e-mails para todos os membros
        
        Args:
            membros: Lista de dicionários com 'nome' e 'email'
            assunto: Assunto do e-mail
            corpo: Corpo do e-mail (usar {nome} para personalização)
        """
        self.resultados['total'] = len(membros)
        
        try:
            # Conecta ao servidor SMTP
            print(f"\n🔄 Conectando ao servidor {self.smtp_server}...")
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email_sender, self.password)
            print("✓ Conectado com sucesso!\n")
            
            # Envia e-mail para cada membro
            for i, membro in enumerate(membros, 1):
                try:
                    mensagem = self.criar_mensagem(
                        membro['nome'],
                        membro['email'],
                        assunto,
                        corpo,
                        idade=membro.get('idade_atual')
                    )
                    
                    server.send_message(mensagem)
                    
                    self.resultados['enviados'].append({
                        'nome': membro['nome'],
                        'email': membro['email'],
                        'data_nascimento': membro.get('data_nascimento', 'Não informada'),
                        'timestamp': datetime.now().isoformat()
                    })
                    
                    data_nasc = membro.get('data_nascimento', 'N/A')
                    print(f"✓ [{i}/{len(membros)}] {membro['nome']} | Nasc: {data_nasc} | {membro['email']}")
                    
                except Exception as e:
                    self.resultados['falhados'].append({
                        'nome': membro['nome'],
                        'email': membro['email'],
                        'data_nascimento': membro.get('data_nascimento', 'Não informada'),
                        'erro': str(e),
                        'timestamp': datetime.now().isoformat()
                    })
                    
                    print(f"✗ [{i}/{len(membros)}] Falha ao enviar para {membro['nome']} ({membro['email']}): {e}")
            
            server.quit()
            print("\n✓ Desconectado do servidor")
            
        except Exception as e:
            print(f"\n✗ Erro na conexão SMTP: {e}")
    
    def gerar_relatorio(self, salvar_arquivo=True):
        """
        Gera relatório dos envios
        
        Args:
            salvar_arquivo: Se True, salva relatório em JSON
            
        Returns:
            Dicionário com resultados
        """
        print("\n" + "="*60)
        print("📊 RELATÓRIO DE ENVIO DE E-MAILS")
        print("="*60)
        print(f"Total de e-mails: {self.resultados['total']}")
        print(f"✓ Enviados com sucesso: {len(self.resultados['enviados'])}")
        print(f"✗ Falhados: {len(self.resultados['falhados'])}")
        print(f"Taxa de sucesso: {(len(self.resultados['enviados'])/self.resultados['total']*100) if self.resultados['total'] > 0 else 0:.1f}%")
        
        if self.resultados['enviados']:
            print("\n✓ E-MAILS ENVIADOS:")
            for item in self.resultados['enviados']:
                data_nasc = item.get('data_nascimento', 'N/A')
                print(f"  • {item['nome']} | Nasc: {data_nasc} | {item['email']}")
        
        if self.resultados['falhados']:
            print("\n✗ E-MAILS FALHADOS:")
            for item in self.resultados['falhados']:
                data_nasc = item.get('data_nascimento', 'N/A')
                print(f"  • {item['nome']} | Nasc: {data_nasc} | {item['email']}")
                print(f"    Erro: {item['erro']}")
        
        print("="*60)
        
        if salvar_arquivo:
            nome_arquivo = f"relatorio_emails_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                json.dump(self.resultados, f, ensure_ascii=False, indent=2)
            print(f"\n💾 Relatório salvo em: {nome_arquivo}")
        
        return self.resultados


# ============================================================================
# CONFIGURAÇÃO E USO
# ============================================================================

if __name__ == "__main__":
    # ========================================================================
    # ⚙️ CONFIGURAÇÃO - PREENCHA SUAS CREDENCIAIS AQUI
    # ========================================================================
    # 
    # PARA GMAIL:
    # 1. Ative a verificação em 2 etapas: https://myaccount.google.com/security
    # 2. Crie uma senha de app: https://myaccount.google.com/apppasswords
    # 3. Copie a senha de 16 caracteres e cole abaixo (pode manter os espaços)
    #
    # PARA OUTLOOK/HOTMAIL:
    # smtp_server: 'smtp-mail.outlook.com'
    # Use sua senha normal do Outlook
    # ========================================================================
    
    CONFIG = {
        'smtp_server': 'smtp.gmail.com',  # Para Gmail | Para Outlook: 'smtp-mail.outlook.com'
        'smtp_port': 587,
        'email_sender': 'higorkiller72br@gmail.com',  # ← COLOQUE SEU E-MAIL AQUI
        'password': 'jrkm wuwz abgj ltze',      # ← COLOQUE SUA SENHA DE APP AQUI
    }
    
    # Validação básica
    if 'seu-email' in CONFIG['email_sender'] or 'xxxx' in CONFIG['password']:
        print("\n❌ ERRO: Você precisa configurar suas credenciais!")
        print("\n📝 Abra o arquivo 'enviar_emails.py' e configure:")
        print("   • Linha 224: Seu e-mail")
        print("   • Linha 225: Sua senha de app do Gmail")
        print("\n💡 Para criar senha de app: https://myaccount.google.com/apppasswords")
        exit(1)
    
    # Caminho para o PDF
    PDF_PATH = 'Lista de Membros.pdf'
    
    # Assunto e corpo do e-mail
    ASSUNTO = '🎉 Feliz Aniversário!'
    
    CORPO_EMAIL = """
    <html>
        <body style="font-family: Arial, sans-serif; padding: 20px; background-color: #f5f5f5;">
            <div style="max-width: 600px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 5px rgba(0,0,0,0.1);">
                <h1 style="color: #ff6b6b; text-align: center;">🎂 Feliz Aniversário! 🎉</h1>
                
                <p style="font-size: 16px; color: #333;">Olá <strong>{nome}</strong>,</p>
                
                <p style="font-size: 18px; color: #ff6b6b; text-align: center; font-weight: bold;">
                    Parabéns pelos seus {idade} anos! 🎊
                </p>
                
                <p style="font-size: 16px; color: #333; line-height: 1.6;">
                    Desejamos a você um feliz aniversário! Que este novo ano da sua vida seja repleto de 
                    alegrias, realizações e momentos especiais.
                </p>
                
                <p style="font-size: 16px; color: #333; line-height: 1.6;">
                    Que todos os seus sonhos se realizem e que você continue sendo essa pessoa incrível 
                    que você é!
                </p>
                
                <div style="text-align: center; margin: 30px 0;">
                    <p style="font-size: 24px; color: #ff6b6b;">🎈 🎁 🎊 🎉 🎂</p>
                </div>
                
                <p style="font-size: 16px; color: #333;">
                    Com carinho,<br>
                    <strong>Equipe</strong>
                </p>
                
                <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
                
                <p style="font-size: 12px; color: #999; text-align: center;">
                    Este é um e-mail automático enviado com muito carinho ❤️
                </p>
            </div>
        </body>
    </html>
    """
    
    # Executa o script
    print("="*60)
    print("📧 SISTEMA DE ENVIO DE E-MAILS")
    print("="*60)
    
    # Inicializa o sender
    sender = EmailSender(
        CONFIG['smtp_server'],
        CONFIG['smtp_port'],
        CONFIG['email_sender'],
        CONFIG['password']
    )
    
    # Extrai membros do PDF
    print(f"\n📄 Lendo arquivo: {PDF_PATH}")
    membros = sender.extrair_emails_pdf(PDF_PATH)
    
    if not membros:
        print("\n⚠️  Nenhum e-mail encontrado no PDF!")
        print("Verifique se o PDF contém e-mails no formato correto.")
        exit(1)
    
    # ========================================================================
    # FILTRO DE ANIVERSARIANTES DO DIA
    # ========================================================================
    import sys
    
    # Verifica se deve enviar para todos ou só aniversariantes de hoje
    enviar_para_todos = '--todos' in sys.argv or '--all' in sys.argv
    
    if enviar_para_todos:
        print(f"\n⚠️  MODO: Enviar para TODOS ({len(membros)} pessoas)")
        aniversariantes = membros
    else:
        # Filtra apenas aniversariantes de hoje
        hoje = datetime.now()
        aniversariantes = sender.filtrar_aniversariantes_do_dia(membros)
        
        print(f"\n📅 Data de hoje: {hoje.strftime('%d/%m/%Y')}")
        print(f"🎂 Aniversariantes encontrados: {len(aniversariantes)}")
        
        if aniversariantes:
            print("\n🎉 ANIVERSARIANTES DE HOJE:")
            for pessoa in aniversariantes:
                print(f"  • {pessoa['nome']} - {pessoa['idade_atual']} anos")
        else:
            print("\n✅ Nenhum aniversariante hoje. Nada a fazer!")
            exit(0)
    
    # Confirmação antes de enviar
    print(f"\n⚠️  Você está prestes a enviar {len(aniversariantes)} e-mails.")
    resposta = input("Deseja continuar? (s/n): ")
    
    if resposta.lower() != 's':
        print("❌ Operação cancelada.")
        exit(0)
    
    # Envia os e-mails
    sender.enviar_emails(aniversariantes, ASSUNTO, CORPO_EMAIL)
    
    # Gera relatório
    sender.gerar_relatorio(salvar_arquivo=True)
