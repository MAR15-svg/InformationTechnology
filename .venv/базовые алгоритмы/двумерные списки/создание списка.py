from random import randint
mas1= [0]*3
for i in range(3):
    mas1[i]=[0]*3
print(mas1)

for i in range(3):
    for j in range(3):
        print(mas1[i][j], end='')
print()

for i in range(3):
    for j in range(3):
        mas1[i][j]= randint(0, 100)

for i in range(5):
    print('%2d' % (mas1[i][j]), end='')
print()