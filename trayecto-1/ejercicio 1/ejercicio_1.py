# Leer tres números
a = float(input("Ingrese el primer número: "))
b = float(input("Ingrese el segundo número: "))
c = float(input("Ingrese el tercer número: "))

# Ordenar de menor a mayor
if a > b:
    a, b = b, a

if a > c:
    a, c = c, a

if b > c:
    b, c = c, b

# Mostrar resultado
print("Números ordenados:", a, b, c)

'''Prompt: dame en python un algoritmo ordena correctamente tres números, incluso si hay iguales.'''