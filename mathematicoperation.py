import numpy as np

# x = np.array([1,2,3])
# y = np.array([4,5,6])

# print("x + y:", x+y)
# print("x - y:", x-y)
# print("x * y:", x*y)
# print("x / y:", x/y)
# # Aggregate functions: sum, max, min, mean, std, etc. NumPy arrays = fast calculations
# print("Sum of x:", np.sum(x))  # 1+2+3 = 6
# print("Max of y:", np.max(y))  #max([4,5,6]) =6
# print("Min of y:", np.min(y))  #min([4,5,6]) = 4
# print("Mean of y:", np.mean(y)) ## (4+5+6)/3 = 5.0 Mean / Average


# 2D Arrays – Element-wise Operations
a = np.array([[1, 2, 3],
              [4, 5, 6]])
b = np.array([[6, 5, 4],
              [3, 2, 1]])

print("a + b =\n", a + b)
print("a * b =\n", a * b)
print("Sum of a =", np.sum(a))
print("Mean of b =", np.mean(b))
