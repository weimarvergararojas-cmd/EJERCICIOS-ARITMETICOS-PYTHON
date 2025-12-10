def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def restar():
    a = leer_float("Minuendo (primero): ")
    b = leer_float("Sustraendo (segundo): ")
    print(f"Resta: {a - b}")

def menu():
    while True:
        print("\n1) Restar\n0) Salir")
        if input("Opción: ")=="1":
            restar()
        else:
            break

if __name__=="__main__":
    menu()
