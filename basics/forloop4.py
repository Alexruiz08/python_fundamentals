# Crea un programa que nos extrae todos los números pares de una serie de numero del 1 al 100 y nos indica si es par o impar

for n in range(1, 101):
    if n % 2 == 0:
        print(f"{n} es un numero par")
    else:
        print(f"{n} es un numero impar")
