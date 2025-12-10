import math

def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def raiz_cuadrada():
    n = leer_float("Número (>=0): ")
    if n < 0:
        print("No se puede calcular raíz de número negativo.")
    else:
        print(f"Raíz cuadrada: {math.sqrt(n)}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            raiz_cuadrada()
        else:
            break

if __name__=="__main__":
    menu()
