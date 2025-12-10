def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def area_trapecio():
    b1 = leer_float("Base mayor: ")
    b2 = leer_float("Base menor: ")
    h = leer_float("Altura: ")
    area = ((b1 + b2) / 2) * h
    print(f"Área del trapecio: {area}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            area_trapecio()
        elif op=="0":
            break

if __name__=="__main__":
    menu()
