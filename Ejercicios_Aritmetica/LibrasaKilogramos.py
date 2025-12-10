def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def libras_a_kilogramos():
    lb = leer_float("Libras: ")
    print(f"{lb} lb = {lb * 0.45359237} kg")

def menu():
    while True:
        print("\n1) Convertir\n0) Salir")
        if input("Opción: ")=="1":
            libras_a_kilogramos()
        else:
            break

if __name__=="__main__":
    menu()
