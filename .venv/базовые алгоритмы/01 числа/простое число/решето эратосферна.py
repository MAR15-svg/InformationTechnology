def resheto(n):
    lst = [True] * n
    lst[0] = lst[1] = False
    for k in range(2, n):
        if lst[k]:
            for i in range(2 * k, n, k):
                lst[i] = False
    return lst
lst = resheto(20)
for i in range (19):
    print(i, '-', 'простое' if lst[i] else 'составное')