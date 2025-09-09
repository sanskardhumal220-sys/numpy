import numpy as np

arr = np.arange(1,10)
print("Original Array:", arr)  # [1 2 3 4 5 6 7 8 9]

print("Mean:", np.mean(arr)) ## Sum of elements / total elements (1+2+…+9)/9 = 5.0
print("Median:", np.median(arr))  #Middle element in sorted array
print("Standard Deviation:", np.std(arr))

# Reshape
arr_reshaped = arr.reshape(3,3)  #1D array → 2D array (3 rows × 3 columns)
print("Reshaped 3x3:\n", arr_reshaped)

# Flatten
arr_flat = arr_reshaped.flatten()  #2D array → 1D array
print("Flattened:", arr_flat)