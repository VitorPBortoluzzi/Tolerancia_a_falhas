import random

#Atrasado
def consenso_bizantino(processos, falhos):
    print(f"\n--- Teste com {processos} processos e {falhos} falhos ---")
    # Verificação da condição de Lamport
    if processos >= 3 * falhos + 1:
        print(f"[OK] Fórmula satisfeita: n={processos}, f={falhos} -> n ≥ 3f+1")
        print("=> Consenso teoricamente possível.")
    else:
        print(f"[ALERTA] Fórmula NÃO satisfeita: n={processos}, f={falhos} -> n < 3f+1")
        print("=> Consenso seguro não pode ser garantido.")

    votos = []
    log = []

    for i in range(processos):
        if i < falhos:
            # Os primeiros 'falhos' processos são bizantinos e podem enviar 
            # votos imprevisíveis, incluindo valores inválidos como 2,3 e 4.
            voto = random.choice([0, 1, 2, 3, 4])
            votos.append(voto)
            log.append(f" Processo {i} (BIZANTINO) enviou: {voto}")
            
        else:
            # Os demais processos são corretos e votam apenas 0 ou 1.
            voto = random.choice([0,1])
            votos.append(voto)
            log.append(f" Processo {i} enviou: {voto}")
        
    # Esta linha filtra a lista 'votos' para considerar apenas os valores válidos 0 e 1,
    # ignorando o valor 2, que representa votos inválidos ou arbitrários gerados pelos processos bizantinos.
    # Como o consenso deve ser tomado apenas com base em votos legítimos, esta filtragem é necessária.
    votos_validos = [v for v in votos if v in (0, 1)]   #list comprehension em python
    votos_bizantinos = votos[:falhos]

    print("Votos (incluindo bizantinos):", votos)
    print("Votos Corretos:",votos_validos)
    print("Votos Bizantinos:",votos_bizantinos)
    for _ in log:
        print (_)
    ''' faz o mesmo que 
    votos_validos = []
    for v in votos:
    if v in (0, 1):
        votos_validos.append(v)
    '''

    # A decisão final é o valor (0 ou 1) que aparece com mais frequência na lista de votos válidos.
    decisao = max(set(votos_validos), key=votos_validos.count)
    
    print("Decisão final ignorando falhas bizantinas:", decisao)
    print("-" * 80)

# Exemplo: 7 processos, 2 bizantinos
consenso_bizantino(7, 2)
consenso_bizantino(6, 2)  # não atende fórmula