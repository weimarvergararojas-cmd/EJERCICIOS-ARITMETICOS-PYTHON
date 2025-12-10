import math

def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Valor inválido.")

def volumen_esfera():
    r = leer_float("Radio de la esfera: ")
    vol = (4/3) * math.pi * r**3
    print(f"Volumen de la esfera: {vol}")

def menu():
    while True:
        print("\n1) Realizar cálculo\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            volumen_esfera()
        elif op=="0":
            break
        else:
            print("Opción inválida.")

if __name__=="__main__":
    menu()
