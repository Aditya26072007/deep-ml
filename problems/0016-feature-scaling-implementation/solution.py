import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    row,col=data.shape
    normalized_data=np.zeros((row,col))
    standardized_data=np.zeros((row,col))
    for a in range(col):
        col_min  = np.min(data[:,a])
        col_max  = np.max(data[:,a])
        col_mean = np.mean(data[:,a])
        col_std  = np.std(data[:,a])

        standardized_data[:,a]=(data[:,a]-col_mean)/col_std
        normalized_data[:,a]=(data[:,a]-col_min)/(col_max-col_min)


    
    return standardized_data, normalized_data