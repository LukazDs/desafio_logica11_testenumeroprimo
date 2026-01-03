def checar_numero(numero):
    if numero < 2:
        return False

    contador = 2

    while contador <= numero // 2:
        if numero % contador == 0:
            return False
            
        contador += 1

    return True


def imprimir_status():

    numero = int(input("Digite um número: "))
    
    eh_primo = checar_numero(numero)
    
    if eh_primo:
        print(f"\n{numero} é um número primo!")
    
    else:
        print(f"\n{numero} não é um número primo!")


imprimir_status()
