# version 1
print("Version 1")

num = 0
print(type(num))
num = num + 1
print(f"the value of num is {num}")
num = num + 3
print(f"the value of num is {num}")
num = num + 5
print(f"the value of num is {num}")
num = num + 7
print(f"the value of num is {num}")


# version 2
print("Version 2")
# Cambio el valor de increment de 0 a 1, y cambio la suma incremental de 1 a 2
num = 0
increment = 1
print(type(num))
# Escribe
num = num + increment
increment += 2
print(f"the value of num is {num}")

num = num + increment
increment += 2
print(f"the value of num is {num}")

num = num + increment
increment += 2
print(f"the value of num is {num}")

num = num + increment
increment += 2
print(f"the value of num is {num}")


# version 3
print("Version 3")
# Cambio el valor de increment de 0 a 1, y cambio la suma incremental de 1 a 2 igual que en el anterior
num = 0
increment = 1
print(type(num))

for i in range(4):
    num = num + increment
    increment += 2
    print(f"the value of num is {num}")


# version 4
print("Version 4")
# Cambio el valor de num de 1 a 0, y en la sume de increment primero lo multiplico por 2 y después le sumo 1, para que el incremento sea 1, 3, 5, 7
num = 0
print(type(num))
for i in range(4):
    num = num + (2 * i + 1)
    print(f"the value of num is {num}")