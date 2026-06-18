import  numpy as np

array = np.array([1,2,3,4,5], dtype=np.int8)
array1 = np.array([1,2,3,4,5], dtype=np.float64)
array2 = np.array([1,2,3,4,5,0], dtype=np.bool_)
array3 = np.array([1,2,3,4,5], dtype=np.str_)
array4 = np.array(["apple", "banana", "orange"], dtype="<U4")

print(array)
print(array.dtype)
print(f"{array.nbytes} bytes")

print("---------------------")

print(array1)
print(array1.dtype)
print(f"{array1.nbytes} bytes")

print("---------------------")

print(array2)
print(array2.dtype)
print(f"{array2.nbytes} bytes")

print("---------------------")

print(array3)
print(array3.dtype)
print(f"{array3.nbytes} bytes")

print("---------------------")

print(array4)
print(array4.dtype)
print(f"{array4.nbytes} bytes")

print("---------------------------")
array5 = np.array([1,2,3,4,5])
array5 = array5.astype(np.float16)

print(array5)
print(array5.dtype)
print(f"{array5.nbytes} bytes")