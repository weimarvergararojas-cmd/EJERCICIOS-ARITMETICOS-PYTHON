def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def volumen_piramide():
    area_base = leer_float("Área de la base: ")
    altura = leer_float("Altura: ")
    print(f"Volumen: {(1/3) * area_base * altura}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            volumen_piramide()
        elif op=="0":
            break

if __name__=="__main__":
    menu()
