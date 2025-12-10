import math

def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def circunferencia():
    r = leer_float("Radio: ")
    print(f"Circunferencia: {2 * math.pi * r}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            circunferencia()
        else:
            break

if __name__=="__main__":
    menu()
