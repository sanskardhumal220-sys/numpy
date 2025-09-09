import numpy as np

# arr = np.arange(12)
# print("Original:", arr)
# print("Shape:", arr.shape)

# arr2d = arr.reshape(3,4)
# print("Reshaped 3x4:\n", arr2d)
# print("Shape:", arr2d.shape)


arr2d = np.array([[1, 2, 3],
                  [4, 5, 6]])
print("Original 2D Array:\n", arr2d)
print("Shape:", arr2d.shape)

flat = arr2d.flatten()
print("Flattened Array:", flat)
print("Shape:", flat.shape)
# 2D matrix → 1D array me convert