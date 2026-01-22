import smtplib
import PyPDF2
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import json
import os
import sys

# Importa a classe do script principal
sys.path.insert(0, os.path.dirname(__file__))
from enviar_emails import EmailSender

# Configuração via variáveis de ambiente (para GitHub Actions)
CONFIG = {
    'smtp_server': os.getenv('SMTP_SERVER', 'smtp.gmail.com'),
    'smtp_port': int(os.getenv('SMTP_PORT', '587')),
    'email_sender': os.getenv('EMAIL_SENDER'),
    'password': os.getenv('EMAIL_PASSWORD'),
}

# Validação
if not CONFIG['email_sender'] or not CONFIG['password']:
    print("❌ ERRO: Variáveis de ambiente não configuradas!")
    print("Configure: EMAIL_SENDER e EMAIL_PASSWORD")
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

if __name__ == "__main__":
    print("="*60)
    print("📧 SISTEMA AUTOMÁTICO DE E-MAILS DE ANIVERSÁRIO")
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
        exit(1)
    
    # Filtra apenas aniversariantes de hoje
    hoje = datetime.now()
    aniversariantes = sender.filtrar_aniversariantes_do_dia(membros)
    
    print(f"\n📅 Data de hoje: {hoje.strftime('%d/%m/%Y')}")
    print(f"🎂 Aniversariantes encontrados: {len(aniversariantes)}")
    
    if aniversariantes:
        print("\n🎉 ANIVERSARIANTES DE HOJE:")
        for pessoa in aniversariantes:
            print(f"  • {pessoa['nome']} - {pessoa['idade_atual']} anos")
        
        # Envia os e-mails SEM confirmação (modo automático)
        print(f"\n📨 Enviando {len(aniversariantes)} e-mails...")
        sender.enviar_emails(aniversariantes, ASSUNTO, CORPO_EMAIL)
        
        # Gera relatório
        sender.gerar_relatorio(salvar_arquivo=True)
    else:
        print("\n✅ Nenhum aniversariante hoje. Nada a fazer!")
        # Cria relatório vazio
        relatorio_vazio = {
            'data': hoje.isoformat(),
            'aniversariantes': 0,
            'mensagem': 'Nenhum aniversariante hoje'
        }
        nome_arquivo = f"relatorio_emails_{hoje.strftime('%Y%m%d_%H%M%S')}.json"
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            json.dump(relatorio_vazio, f, ensure_ascii=False, indent=2)
        print(f"💾 Relatório salvo em: {nome_arquivo}")
