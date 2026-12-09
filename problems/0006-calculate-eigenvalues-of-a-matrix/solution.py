import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:

    det=(matrix[0][0]*matrix[1][1]) - (matrix[1][0]*matrix[0][1])
    trace=matrix[0][0]+matrix[1][1]
    # x=(tr+-root(tr^2 - 4det))/2
    a1=(trace + np.sqrt(trace*trace - 4*det))/2
    a2=(trace - np.sqrt(trace*trace - 4*det))/2
    eigenvalues=[a1,a2]
    return eigenvalues