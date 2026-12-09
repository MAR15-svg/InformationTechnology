from random import randint
mas1= [0]*3
for i in range(3):
    mas1[i]=[0]*3

for i in range(3):
    for j in range(3):
        mas1[i][j] = randint(1, 9)

print("исходная матрица:")
for i in range(3):
    for j in range(3):
        print(mas1[i][j], end='')
    print()

for i in range(3):
    for j in range(3):
        if i + j < 2:
            mas1[i][j], mas1[2 - j][2 - i] = mas1[2 - j][2 - i], mas1[i][j]
print("перевернутая матрица:")
for i in range(3):
    for j in range(3):
        print(mas1[i][j], end= '')
    print()