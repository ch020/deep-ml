def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    return -1 if len(a[0]) != len(b) else [[sum([x * b[k][j] for k, x in enumerate(a[i])]) for j in range(len(b[0]))] for i in range(len(a))]