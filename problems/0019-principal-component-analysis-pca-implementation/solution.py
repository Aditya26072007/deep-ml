import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    # Your code here
    # Standardize the data
    data_standard=(data-np.mean(data,axis=0))/np.std(data,axis=0)
    #covariance matrix
    cov_mat=np.cov(data_standard,rowvar=False)
    #eigens
    # eigh returns eigenvalues in ascending order
    eigenvalues,eigenvectors=np.linalg.eigh(cov_mat)

    #sort by decreasing eigen values
    idx=np.argsort(eigenvalues)[::-1]
    eigenvectors_sorted=eigenvectors[:,idx]

    #select the top k for pca
    new_features=eigenvectors_sorted[:,:k]

    # Fix direction: make first non-zero element of each eigenvector positive
    for j in range(k):
        for i in range(new_features.shape[0]):
            if np.abs(new_features[i,j]) >1e-10:
                if new_features[i,j]<0:
                    new_features[:,j]*=-1
                    break

    return np.round(new_features.real,4)



    pass
