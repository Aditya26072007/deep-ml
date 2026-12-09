import numpy as np
def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    arr=np.array(T)
    det_t=np.linalg.det(arr);
    brr=np.array(S)
    det_s=np.linalg.det(brr);
    if np.isclose(det_s,0) or np.isclose(det_t,0) : return -1
    transformed_matrix =np.array(A)@brr
    arr=np.linalg.inv(arr)
    transformed_matrix=arr@transformed_matrix
    return transformed_matrix.tolist()