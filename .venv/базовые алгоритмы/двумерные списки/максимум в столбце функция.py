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

def find_max_in_colums(matrix):
    max_values = [0, 0, 0]
    for j in range(3):
        max_v_stolbce = matrix[0][j]
        for i in range(1, 3):
            if matrix[i][j] > max_v_stolbce:
                max_v_stolbce = matrix[i][j]
        max_values[j] = max_v_stolbce
    return max_values

result = find_max_in_colums(mas1)
print("максимум в столбцах:", result)