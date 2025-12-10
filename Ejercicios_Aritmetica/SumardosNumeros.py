def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def sumar():
    a = leer_float("Primer número: ")
    b = leer_float("Segundo número: ")
    print(f"Suma: {a + b}")

def menu():
    while True:
        print("\n1) Sumar\n0) Salir")
        if input("Opción: ")=="1":
            sumar()
        else:
            break

if __name__=="__main__":
    menu()
