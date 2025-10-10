def soma_binaria(a, b):
    #Soma duas strings binárias de 8 bits e retorna o resultado com overflow ajustado.
    soma = bin(int(a, 2) + int(b, 2))[2:]  # soma em binário, remove '0b'
    if len(soma) > 8:
        # se houver overflow, soma o bit que passou
        soma = bin(int(soma[-8:], 2) + int(soma[:-8], 2))[2:]
    return soma.zfill(8)


def complemento_1(bits):
    #Inverte os bits (complemento de 1).
    return ''.join('1' if b == '0' else '0' for b in bits)


def calcular_checksum(msg1, msg2):
    #Calcula o checksum de duas mensagens de 8 bits.
    soma = soma_binaria(msg1, msg2)
    return complemento_1(soma)


def verificar_checksum(msg1, msg2, checksum):
    #Verifica se o checksum está correto.
    soma_total = soma_binaria(soma_binaria(msg1, msg2), checksum)
    return soma_total == '11111111'


# ---- PROGRAMA PRINCIPAL ----
print("=== Verificador de Checksum (8 bits) ===")

# Escolher modo de entrada
modo = input("Deseja digitar as mensagens (D) ou usar lista padrão (L)? ").upper()

if modo == 'D':
    msg1 = input("Digite a primeira mensagem (8 bits): ")
    msg2 = input("Digite a segunda mensagem (8 bits): ")
else:
    # Lista de teste
    msg1, msg2 = '10101010', '11001100'
    print(f"Mensagens carregadas: {msg1}, {msg2}")

# Cálculo e verificação
checksum = calcular_checksum(msg1, msg2)
print(f"\nChecksum calculado: {checksum}")

recebido = input("Digite o checksum recebido para verificar (ou pressione Enter para usar o calculado): ")
if not recebido:
    recebido = checksum

if verificar_checksum(msg1, msg2, recebido):
    print("\n Checksum CORRETO — Nenhum erro detectado.")
else:
    print("\n Checksum INCORRETO — Erro detectado na transmissão.")