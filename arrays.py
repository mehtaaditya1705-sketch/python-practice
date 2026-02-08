import numpy as np

# 1D array 
ar_1D = np.array([1, 2, 3, 4, 5])
print("1D Array:")
print(ar_1D)

# 2D array
ar_2D = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [6, 7, 8]
])
print("\n2D Array:")
print(ar_2D)

# Multidimensional (3D) array
ar_3D = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])
print("\n3D Array:")
print(ar_3D)
print("Shape:", ar_3D.shape)
