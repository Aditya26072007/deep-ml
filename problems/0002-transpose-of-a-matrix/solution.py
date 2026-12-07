def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here

    x=len(a)
    y=len(a[0])
    ans = [[0] * x for i in range(y)] 
    # ans = [[0 for j in range(x)] for i in range(y)]
    for i in range(x):
        for j in range(y):
            ans[j][i]=a[i][j]
    return ans
    pass