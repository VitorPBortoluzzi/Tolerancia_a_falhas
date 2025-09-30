import random
#Atrasado
# Função que simula um consenso entre um número dado de processos
def consenso(processos):
    # Cada processo "vota" randomicamente 0 ou 1
    for _ in range(5):
        votos = [random.choice([0, 1]) for _ in range(processos)]
        print("Votos recebidos:", votos)
        
        # Contar quantas vezes cada valor aparece
        contagem_0 = votos.count(0)
        contagem_1 = votos.count(1)
        
        if contagem_0 > contagem_1:
            decisao = 0
        elif contagem_1 > contagem_0:
            decisao = 1
        else:
            decisao = "empate"
        #decisao = max(set(votos), key=votos.count)
        print("Decisão final (consenso):", decisao)


# Exemplo de execução da função com 4 processos
consenso(4)