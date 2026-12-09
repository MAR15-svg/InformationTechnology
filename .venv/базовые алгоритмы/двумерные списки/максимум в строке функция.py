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

def find_max_in_rows(matrix):
    max_values = [0, 0, 0]
    for i in range(3):
        max_v_stroke = matrix[i][0]
        for j in range(1, 3):
            if matrix[i][j] > max_v_stroke:
                max_v_stroke = matrix[i][j]
        max_values[i] = max_v_stroke
    return max_values

result = find_max_in_rows(mas1)
print("максимум в стоках:", result)