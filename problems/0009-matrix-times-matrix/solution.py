def matrixmul(a:list[list[int|float]], b:list[list[int|float]])-> list[list[int|float]]:
    x=len(a)
    y=len(a[0])
    u=len(b)
    v=len(b[0])
    if y!=u : return -1
    c = [[0 for _ in range(v)] for _ in range(x)]
    for i in range(x):
        for j in range(v):
            for k in range(u):
                c[i][j]+=(a[i][k]*b[k][j])


    return c