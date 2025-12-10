def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def mayor():
    a = leer_float("Primero: ")
    b = leer_float("Segundo: ")
    if a > b:
        print(f"Mayor: {a}")
    elif b > a:
        print(f"Mayor: {b}")
    else:
        print("Son iguales.")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            mayor()
        else:
            break

if __name__=="__main__":
    menu()
