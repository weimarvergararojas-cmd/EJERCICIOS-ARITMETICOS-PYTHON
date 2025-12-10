def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def multiplicar():
    a = leer_float("Primer número: ")
    b = leer_float("Segundo número: ")
    print(f"Producto: {a * b}")

def menu():
    while True:
        print("\n1) Multiplicar\n0) Salir")
        if input("Opción: ")=="1":
            multiplicar()
        else:
            break

if __name__=="__main__":
    menu()
