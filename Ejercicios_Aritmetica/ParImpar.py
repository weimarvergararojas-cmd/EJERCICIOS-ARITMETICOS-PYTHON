# Ejercicio: Determinar si un número es par o impar usando el operador módulo (%)

def determinar_par_impar():
    """
    Solicita un número al usuario y determina si es par o impar.
    Retorna una cadena con el resultado.
    """
    numero = int(input("Ingrese un número: "))
    
    if numero % 2 == 0:
        return f"El número {numero} es PAR."
    else:
        return f"El número {numero} es IMPAR."


def menu():
    """
    Menú del ejercicio: permite realizar el cálculo o salir.
    """
    while True:
        print("\n=== MENÚ: PAR O IMPAR ===")
        print("1. Determinar si un número es par o impar")
        print("2. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            resultado = determinar_par_impar()
            print("\nResultado:")
            print(resultado)
        elif opcion == "2":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


# Punto de entrada del programa
if __name__ == "__main__":
    menu()
