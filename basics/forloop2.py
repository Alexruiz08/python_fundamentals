#Primer bucle
print("Primer bucle")
num = 0
print(type(num))

num = num + 1
print(f"El valor de num es {num}")
num = num + 2
print(f"El valor de num es {num}")
num = num + 3
print(f"El valor de num es {num}")
num = num + 4
print(f"El valor de num es {num}")

#Segundo bucle
print("Segundo bucle")
num = 0

for i in range(3, 10):
    num = num + i
    print(f"El valor de num es {num}")
    
#Tercer bucle
print("Tercer bucle")
num = 0
increment = 3

num = num + increment

for i in range(1, 10):
    num = num + increment
    increment += 1
    print(f"El valor de num es {num}")