def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def dolares_a_euros():
    tasa = leer_float("Tasa (1 USD = ? EUR): ")
    usd = leer_float("USD a convertir: ")
    print(f"{usd} USD = {usd * tasa} EUR")

def menu():
    while True:
        print("\n1) Convertir\n0) Salir")
        o = input("Opción: ")
        if o=="1":
            dolares_a_euros()
        elif o=="0":
            break

if __name__=="__main__":
    menu()
