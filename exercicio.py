def is_prime(numero):
    if numero <= 1:
        return False
    
    for i in range(2, numero):
        if numero % i == 0:
            return False
        
    return True
numeroEscolhido = int(input('Digite um número: '))
verificador = is_prime(numeroEscolhido)
print(verificador)
    
