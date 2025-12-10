def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def descuento_10():
    precio = leer_float("Precio: ")
    descuento = precio * 0.10
    print(f"Precio final (10% descuento): {precio - descuento}")

def menu():
    while True:
        print("\n1) Aplicar descuento\n0) Salir")
        if input("Opción: ")=="1":
            descuento_10()
        else:
            break

if __name__=="__main__":
    menu()
