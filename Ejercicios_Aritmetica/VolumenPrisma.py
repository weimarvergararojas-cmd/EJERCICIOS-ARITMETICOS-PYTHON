def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def volumen_prisma_rectangular():
    l = leer_float("Longitud: ")
    a = leer_float("Ancho: ")
    h = leer_float("Altura: ")
    print(f"Volumen: {l * a * h}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            volumen_prisma_rectangular()
        elif op=="0":
            break

if __name__=="__main__":
    menu()
