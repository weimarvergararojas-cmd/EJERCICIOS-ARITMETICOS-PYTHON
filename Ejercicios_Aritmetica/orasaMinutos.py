def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def horas_a_minutos():
    horas = leer_float("Horas: ")
    print(f"{horas} horas = {horas * 60} minutos")

def menu():
    while True:
        print("\n1) Convertir\n0) Salir")
        if input("Opción: ")=="1":
            horas_a_minutos()
        else:
            break

if __name__=="__main__":
    menu()
