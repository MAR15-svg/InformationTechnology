def matreshka(n):
    if n == 1:
        print('матрешечка')
    else:
        print('верх матрешки', n)
        matreshka(n-1)
        print('низ матрешки', n)
matreshka(5)