import numpy as np
def blur(row):
    # row: pixel brightnesses, left to right
    # return one value per pixel that has both neighbours
    # (len(row) - 2 of them)
    kernel = np.full(3, fill_value = 1, dtype=np.int32)
    row_arr = np.asarray(row)
    
    res = []
    for i in range(0, len(row) - 2, 1):
        res.append(row_arr[i:i+3] @ kernel.T / 3)

    return res


