def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def litros_a_galones():
    litros = leer_float("Litros: ")
    print(f"{litros} L = {litros * 0.264172} galones")

def menu():
    while True:
        print("\n1) Convertir\n0) Salir")
        if input("Opción: ")=="1":
            litros_a_galones()
        else:
            break

if __name__=="__main__":
    menu()
