

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir_real(a, b):
    return a / b

def dividir_entera(a, b):
    return a // b

def modulo(a, b):
    return a % b


def menu():
    while True:
        print("\nSelecciona una operación:")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División real")
        print("5. División entera")
        print("6. Módulo")
        print("7. Salir")

        opcion = int(input("Opción: "))

        if opcion == 7:
            print("Saliendo...")
            break


        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))

        if opcion == 1:
            print(f"Resultado de la suma: {sumar(a, b)}")
        elif opcion == 2:
            print(f"Resultado de la resta: {restar(a, b)}")
        elif opcion == 3:
            print(f"Resultado de la multiplicación: {multiplicar(a, b)}")
        elif opcion == 4:
            print(f"Resultado de la división real: {dividir_real(a, b)}")
        elif opcion == 5:
            print(f"Resultado de la división entera: {dividir_entera(a, b)}")
        elif opcion == 6:
            print(f"Resultado del módulo: {modulo(a, b)}")
        else:
            print("Opción no válida.")


menu()