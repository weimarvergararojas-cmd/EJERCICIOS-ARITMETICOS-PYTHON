def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def volumen_cubo():
    lado = leer_float("Lado del cubo: ")
    print(f"Volumen: {lado ** 3}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            volumen_cubo()
        else:
            break

if __name__=="__main__":
    menu()
