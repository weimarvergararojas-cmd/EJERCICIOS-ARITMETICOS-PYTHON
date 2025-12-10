import math

def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Valor inválido. Intenta de nuevo.")

def calcular_area_triangulo():
    b = leer_float("Base del triángulo: ")
    h = leer_float("Altura del triángulo: ")
    area = (b * h) / 2
    print(f"Área del triángulo: {area}")

def menu():
    while True:
        print("\n1) Realizar cálculo\n0) Salir")
        op = input("Elige una opción: ")
        if op == "1":
            calcular_area_triangulo()
        elif op == "0":
            break
        else:
            print("Opción no válida.")

#**************codigo principal**************
if __name__ == "__main__":
    menu()
