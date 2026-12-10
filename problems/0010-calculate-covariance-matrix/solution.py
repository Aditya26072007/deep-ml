def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    n_features=len(vectors)
    n_obs=len(vectors[0])
    means=[sum(features)/n_obs for features in vectors]
    matrix = [[0.0 for _ in range(n_features)] for _ in range(n_features)]
    for i in range(n_features):
        for j in range(i,n_features):
            cov=sum((vectors[i][k]-means[i])*(vectors[j][k]-means[j]) for k in range(n_obs))/(n_obs-1)
            matrix[i][j]=cov
            matrix[j][i]=cov
    return matrix