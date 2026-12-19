def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    a0, a1 = len(a), len(a[0])
    b0, b1 = len(b), len(b[0])
    if a1 != b0: return -1
    
    result = []
    for i in range(a0):
        temp = []
        for j in range(b1):
            u = a[i]
            v = [row[j] for row in b]
            temp.append(sum([x * v[i] for i, x in enumerate(u)]))
        result.append(temp)
    
    return result