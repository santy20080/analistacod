

def fibonacci(n):
    secuencia = [0, 1]
    while len(secuencia) < n:
        secuencia.append(secuencia[-1] + secuencia[-2])
    return secuencia


n = int(input("¿Cuántos términos de la secuencia de Fibonacci deseas ver? "))


print(f"La secuencia de Fibonacci hasta {n} términos es:")
print(fibonacci(n))