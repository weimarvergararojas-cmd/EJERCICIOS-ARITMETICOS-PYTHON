def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def promedio():
    a = leer_float("Primero: ")
    b = leer_float("Segundo: ")
    print(f"Promedio: {(a + b) / 2}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            promedio()
        else:
            break

if __name__=="__main__":
    menu()
