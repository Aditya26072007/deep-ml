def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    x=len(a)
    c=len(a[0])
    d=len(b)
    if c!=d :
        return -1
    ans=[0]*x
    for i in range(x):
        for k in range(c):
            ans[i]+=(a[i][k]*b[k])

    return ans
    pass