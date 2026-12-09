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

for j in range(3):
    max_v_stolbce = mas1[0][j]
    for i in range(1, 3):
        if mas1[i][j] > max_v_stolbce:
            max_v_stolbce = mas1[i][j]
    print(f"в столбце {j + 1} максимум: {max_v_stolbce}")