import numpy as np

# array = np.array([1, 2, 3])

# --------------- scalar arithmetic --------------------
# print(array + 1)
# print(array - 2)
# print(array * 3)
# print(array / 4)
# print(array ** 5)

# ---------------- vectorized math funcs ------------------
# array = np.array([1, 2, 3])
# radii = np.array([1, 2, 3])

# print(np.sqrt(array))
# print(np.round(array))
# print(np.ceil(array))
# print(np.pi)
# print(np.pi * radii ** 2)

# -------------- element-wise arithmetic -----------------
# array1 = np.array([1, 2, 3])
# array2 = np.array([4, 5, 6])
#
# print(array1 + array2)  # [5 7 9]
# print(array1 - array2)  # [-3 -3 -3]
# print(array1 * array2)  #[ 4 10 18]
# print(array1 / array2)  #[0.25 0.4  0.5 ]
# print(array1 ** array2) #[  1  32 729]

# ------------------ Comparison arithmetic --------------------
scores = np.array([91, 55, 100, 73, 82, 64])

print(scores == 100)  # [False False  True False False False]
print(scores >= 60)  # [ True False  True  True  True  True]
print(scores < 60)  # [False  True False False False False]

scores[scores < 60] = 0
print(scores) # [ 91   0 100  73  82  64]
