import math

def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def volumen_cono():
    r = leer_float("Radio: ")
    h = leer_float("Altura: ")
    print(f"Volumen: {(1/3)*math.pi*r**2*h}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            volumen_cono()
        elif op=="0":
            break

if __name__=="__main__":
    menu()
