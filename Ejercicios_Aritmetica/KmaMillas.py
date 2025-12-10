def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def km_a_millas():
    km = leer_float("Kilómetros: ")
    print(f"{km} km = {km * 0.621371} millas")

def menu():
    while True:
        print("\n1) Convertir\n0) Salir")
        if input("Opción: ")=="1":
            km_a_millas()
        else:
            break

if __name__=="__main__":
    menu()
