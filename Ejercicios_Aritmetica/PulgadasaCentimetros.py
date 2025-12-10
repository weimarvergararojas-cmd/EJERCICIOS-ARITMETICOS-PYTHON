def leer_float(msg):
    while True:
        try:
            return float(input(msg))
        except:
            print("Inválido.")

def pulgadas_a_centimetros():
    pul = leer_float("Pulgadas: ")
    print(f"{pul} in = {pul * 2.54} cm")

def menu():
    while True:
        print("\n1) Convertir\n0) Salir")
        if input("Opción: ")=="1":
            pulgadas_a_centimetros()
        else:
            break

if __name__=="__main__":
    menu()
