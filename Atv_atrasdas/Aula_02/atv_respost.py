import time
import random

def enviar_requisicao():
    print(" Enviando requisição ao servidor...")
    time.sleep(1)

    # Simula chance de falha (30% de chance de não responder)
    falha = random.random() < 0.3

    if falha:
        print("  O servidor não respondeu (falha de resposta).")
        return None
    else:
        # Tempo normal de resposta entre 1 e 3 segundos
        tempo_resposta = random.randint(1, 3)
        time.sleep(tempo_resposta)
        resposta = " Resposta recebida com sucesso!"
        return resposta

def cliente():
    print("Iniciando cliente...")
    resposta = enviar_requisicao()

    if resposta is None:
        print(" Falha de resposta detectada! Nenhum retorno do servidor.\n")
    else:
        print(resposta)
        print(" Comunicação concluída.\n")

if __name__ == "__main__":
    for i in range(5):
        print(f"--- Execução {i+1} ---")
        cliente()
        time.sleep(1)
