def leer_int(msg):
    while True:
        try:
            return int(input(msg))
        except:
            print("Inválido.")

def division_entera_resto():
    a = leer_int("Dividendo (entero): ")
    b = leer_int("Divisor (entero): ")
    if b == 0:
        print("No se puede dividir por cero.")
    else:
        print(f"Cociente entero: {a // b}, Resto: {a % b}")

def menu():
    while True:
        print("\n1) Calcular\n0) Salir")
        if input("Opción: ")=="1":
            division_entera_resto()
        else:
            break

if __name__=="__main__":
    menu()
