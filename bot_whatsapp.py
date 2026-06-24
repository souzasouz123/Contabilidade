import time
# Interligando com o sistema de agendamento que você já criou!
from agenda import verificar_disponibilidade, agendar_cliente

def processar_mensagem_whatsapp(numero_cliente, nome_cliente, texto_mensagem):
    """
    Simula o cérebro do robô recebendo uma mensagem do WhatsApp
    e decidindo o que responder automaticamente.
    """
    texto = texto_mensagem.lower().strip()
    
    # 1. Saudação inicial
    if texto in ["olá", "ola", "bom dia", "boa tarde", "oi"]:
        resposta = (
            f"Olá {nome_cliente}! Bem-vindo ao sistema de agendamento automático. ✂️\n"
            "Como posso te ajudar hoje?\n\n"
            "Digite *1* para ver os horários disponíveis\n"
            "Digite *2* para fazer um agendamento rápido"
        )
        return resposta

    # 2. Mostra horários de teste
    elif texto == "1":
        resposta = (
            "🗓️ Nossos horários padrão de atendimento são das 09:00 às 18:00.\n"
            "Para verificar um horário específico ou agendar, digite *2*."
        )
        return resposta

    # 3. Instrução de como agendar de forma simples
    elif texto == "2":
        resposta = (
            "Perfeito! Para agendar, me envie os dados exatamente neste formato:\n\n"
            "*AGENDAR, Data, Hora, Serviço*\n\n"
            "Exemplo: _AGENDAR, 25/06/2026, 14:00, Corte Masculino_"
        )
        return resposta

    # 4. Processa o comando de agendamento vindo do texto
    elif texto.startswith("agendar"):
        try:
            # Divide o texto enviado pelas vírgulas
            partes = texto_mensagem.split(",")
            
            # Pega cada pedaço da mensagem tirando os espaços sobrando
            data = partes[1].strip()
            hora = partes[2].strip()
            servico = partes[3].strip()
            
            # O Python conversa com a sua agenda para tentar salvar!
            resultado = agendar_cliente(data, hora, nome_cliente, servico)
            return resultado
            
        except Exception:
            return "❌ Formato incorreto. Envie assim: *AGENDAR, Data, Hora, Serviço*"
            
    # 5. Mensagem padrão se o robô não entender
    else:
        return "Desculpe, não entendi. 🤖 Digite *Olá* para ver as opções do salão."

# ---ÁREA DE TESTE DO ROBÔ NO TERMINAL ---
if __name__ == "__main__":
    print("\n🤖 ROBÔ DO WHATSAPP INICIADO (Simulação no Terminal) 🤖")
    print("Digite 'sair' para encerrar.\n")
    
    nome_usuario = input("Digite seu nome para simular o cliente: ")
    print(f"\n[Robô]: Olá {nome_usuario}! Mande uma mensagem para mim (Ex: Olá ou 2)")
    
    while True:
        mensagem = input(f"\n[{nome_usuario} via WhatsApp]: ")
        if mensagem.lower() == "sair":
            break
            
        # Simula o tempo de resposta do robô
        time.sleep(0.5) 
        
        # Roda a inteligência do Python
        resposta_do_robo = processar_mensagem_whatsapp("5511999999999", nome_usuario, mensagem)
        print(f"[Robô responde]: \n{resposta_do_robo}")