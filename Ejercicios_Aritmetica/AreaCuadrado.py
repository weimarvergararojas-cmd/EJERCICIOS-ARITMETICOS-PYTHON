def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def area_cuadrado():
    lado = leer_float("Lado: ")
    print(f"Área: {lado * lado}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            area_cuadrado()
        elif op=="0":
            break

if __name__=="__main__":
    menu()
