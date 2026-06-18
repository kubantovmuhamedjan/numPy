import numpy as np

# array = np.array([[1, 2, 3],
#                   [4, 5, 6]])
#
# np.save("data", array)

array = np.load("data.npy")

print(array)

array1 =  np.array([[1,2,3],[4,5,6]])
array2 =  np.array([[1,2,3],[4,5,6]])
np.savez("dataa", array1, array2)
print("NumPy arrays saved")
