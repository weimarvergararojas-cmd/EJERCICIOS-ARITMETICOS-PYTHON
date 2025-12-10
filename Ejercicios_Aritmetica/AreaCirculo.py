import math

def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def area_circulo():
    r = leer_float("Radio: ")
    print(f"Área: {math.pi * r**2}")

def menu():
    while True:
        print("\n1) Calcular área\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            area_circulo()
        elif op=="0":
            break
        else:
            print("Inválida.")

if __name__=="__main__":
    menu()
