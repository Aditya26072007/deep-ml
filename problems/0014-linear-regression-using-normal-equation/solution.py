import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    #theta= (X^T *x)^-1 *x^T * y
    X= np.array(X)
    Y=np.array(y).reshape(-1, 1)
    X_t=X.T
    theta=np.linalg.inv(X_t.dot(X)).dot(X_t).dot(Y)
    theta=np.round(theta,4).flatten().tolist()
    return theta