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
    max_v_stroke = mas1[i][0]
    for j in range(1, 3):
        if mas1[i][j] > max_v_stroke:
            max_v_stroke = mas1[i][j]
    print(f"в строке {i + 1} максимум: {max_v_stroke}")
