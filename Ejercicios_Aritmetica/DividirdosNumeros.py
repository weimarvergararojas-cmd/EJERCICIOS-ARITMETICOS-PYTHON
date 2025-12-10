def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def dividir():
    a = leer_float("Dividendo: ")
    b = leer_float("Divisor: ")
    if b == 0:
        print("Error: división por cero.")
    else:
        print(f"Cociente: {a / b}")

def menu():
    while True:
        print("\n1) Dividir\n0) Salir")
        if input("Opción: ")=="1":
            dividir()
        else:
            break

if __name__=="__main__":
    menu()
