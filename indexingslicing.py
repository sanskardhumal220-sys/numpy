import numpy as np
# arr1d = np.array([10, 20, 30, 40, 50])

# # 1D indexing
# print("arr1d[0]:", arr1d[0])
# print("arr1d[1:4]:", arr1d[1:4])
# print("arr1d[::-1]:", arr1d[::-1]) #Reverse the array

arr2d = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print("arr2d[0,1]:", arr2d[0,1]) # Row 0, Column 1
print("arr2d[1,1]:", arr2d[1,1])
print("arr2d[:,2]:", arr2d[:,2]) # : All rows, Column 2