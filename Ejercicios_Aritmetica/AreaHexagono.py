import math

def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def area_hexagono_reg():
    lado = leer_float("Lado del hexágono: ")
    area = (3 * math.sqrt(3) / 2) * lado**2
    print(f"Área: {area}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            area_hexagono_reg()
        else:
            break

if __name__=="__main__":
    menu()
