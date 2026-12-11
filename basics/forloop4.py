# Crea un programa que nos extrae todos los números pares de una serie de numero del 1 al 100 y nos indica si es par o impar
# Si el resto (%) es 0 es par, si no es impar
for n in range(1, 101):
    if n % 2 == 0:
        print(f"{n} es un numero par")
    else:
        print(f"{n} es un numero impar")

n = 0

# Definir una FUNCIÓN para que defina si un numero es par o impar hasta que llegue a un numero (n)
def evenNumbers(n):
    for i in range(n):
        if i % 2 == 0:
            print(f"{i} es un numero par")
        else:
            print(f"{i} es un numero impar")

# Llamar a la función con un número ingresado por el usuario
evenNumbers(int(input("Escribe un numero para ver si todos sus numeros anteriores son pares o impares: ")))
