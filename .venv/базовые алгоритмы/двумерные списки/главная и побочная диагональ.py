from random import randint
mas1= [0]*3
for i in range(3):
    mas1[i]=[0]*3
print(mas1)

x = 1
for i in range(3):
    for j in range(3):
        mas1[i][j] = x
        x += 1

print("было:")
for i in range(3):
    for j in range(3):
        print(mas1[i][j], end= '')
    print()

for i in range(3):
    for j in range(i + 1, 3):
        mas1[i][j], mas1[j][i] = mas1[j][i], mas1[i][j]
        
print("стало:")
for i in range(3):
    for j in range(3):
        print(mas1[i][j], end = '')
    print()

