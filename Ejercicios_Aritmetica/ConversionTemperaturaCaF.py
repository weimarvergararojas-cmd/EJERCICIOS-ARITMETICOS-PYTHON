def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def celsius_a_fahrenheit():
    c = leer_float("Grados Celsius: ")
    f = (c * 9/5) + 32
    print(f"{c} °C = {f} °F")

def menu():
    while True:
        print("\n1) Convertir\n0) Salir")
        op = input("Opción: ")
        if op=="1":
            celsius_a_fahrenheit()
        elif op=="0":
            break

if __name__=="__main__":
    menu()
