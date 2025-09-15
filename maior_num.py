def maior_numero(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

print("Digite três números para descobrir qual é o maior:")
num1 = float(input("Primeiro número: "))
num2 = float(input("Segundo número: "))
num3 = float(input("Terceiro número: "))

maior = maior_numero(num1, num2, num3)
print(f"\nO maior número é: {maior}")
