

def es_perfecto(num):
    
    divisores = [i for i in range(1, num) if num % i == 0]
    return sum(divisores) == num


numero = int(input("Ingresa un número: "))


if es_perfecto(numero):
    print(f"{numero} es un número perfecto.")
else:
    print(f"{numero} no es un número perfecto.")