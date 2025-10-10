import time
import random

def executar_tarefa(tempo_limite):
    print("Iniciando tarefa...")

    # Simula o tempo que o processo realmente leva (entre 1 e 5 segundos)
    tempo_real = random.randint(1, 5)
    print(f"O processo levará {tempo_real}s para responder (limite: {tempo_limite}s).")

    time.sleep(tempo_real)

    # Verifica se o processo respondeu dentro do tempo esperado
    if tempo_real > tempo_limite:
        print(" Falha por temporização detectada! A resposta demorou demais.")
    else:
        print(" Tarefa concluída dentro do tempo limite.")

# Simulação
if __name__ == "__main__":
    for i in range(3):
        print(f"\n--- Execução {i+1} ---")
        executar_tarefa(tempo_limite=3)
