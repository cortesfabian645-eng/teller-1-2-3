nums = [int(input("Número: ")) for _ in range(4)]
print(sum(map(abs, nums)))

n = float(input("Número decimal: "))
print(int(n))

n = int(input("Número entero: "))
print(float(n))

texto = input("Número en texto: ")
print(int(texto))

texto = input("Número en texto: ")
print(float(texto))

texto = input("Número complejo en texto (ej: 2+3j): ")
print(complex(texto))