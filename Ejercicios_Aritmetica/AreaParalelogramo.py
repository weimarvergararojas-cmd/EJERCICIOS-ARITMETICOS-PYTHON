def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def area_paralelogramo():
    b = leer_float("Base: ")
    h = leer_float("Altura: ")
    print(f"Área: {b * h}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        o = input("Opción: ")
        if o=="1":
            area_paralelogramo()
        elif o=="0":
            break

if __name__=="__main__":
    menu()
