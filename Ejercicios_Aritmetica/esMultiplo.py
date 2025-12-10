def leer_int(msg):
    while True:
        try:
            return int(input(msg))
        except:
            print("Inválido.")

def es_multiplo():
    a = leer_int("Número a comprobar: ")
    b = leer_int("¿Múltiplo de?: ")
    if b == 0:
        print("No se puede comprobar múltiplo con 0.")
    else:
        print(f"{a} {'es' if a % b == 0 else 'no es'} múltiplo de {b}")

def menu():
    while True:
        print("\n1) Comprobar\n0) Salir")
        if input("Opción: ")=="1":
            es_multiplo()
        else:
            break

if __name__=="__main__":
    menu()
