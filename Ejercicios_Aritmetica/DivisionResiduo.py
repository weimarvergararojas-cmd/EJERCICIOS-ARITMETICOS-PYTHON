def leer_int(msg):
    while True:
        try:
            return int(input(msg))
        except:
            print("Inválido.")

def residuo():
    a = leer_int("Primer entero: ")
    b = leer_int("Segundo entero: ")
    if b == 0:
        print("División por cero.")
    else:
        print(f"Residuo: {a % b}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            residuo()
        else:
            break

if __name__=="__main__":
    menu()
