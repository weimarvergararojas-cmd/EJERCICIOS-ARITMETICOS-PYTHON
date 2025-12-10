def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def porcentaje():
    monto = leer_float("Monto: ")
    porc = leer_float("Porcentaje (ej: 5 para 5%): ")
    print(f"{porc}% de {monto} = {monto * porc / 100}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            porcentaje()
        else:
            break

if __name__=="__main__":
    menu()
