def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except ValueError:
            print("Entrada inválida.")

def area_rectangulo():
    largo = leer_float("Largo: ")
    ancho = leer_float("Ancho: ")
    print(f"Área: {largo * ancho}")

def menu():
    while True:
        print("\n1) Calcular área\n0) Salir")
        o = input("Opción: ")
        if o=="1":
            area_rectangulo()
        elif o=="0":
            break
        else:
            print("Inválido.")

if __name__=="__main__":
    menu()
