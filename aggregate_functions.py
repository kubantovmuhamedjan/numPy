import  numpy as np

array = np.array([[1,2,3,4,5],
                  [6,7,8,9,10]])
#
# print(np.sum(array))
# print(np.min(array))
# print(np.max(array))
# print(np.mean(array))
# print(np.std(array)) # standard deviation
# print(np.var(array)) # variance
# print(np.argmin(array)) # 0 index min number
# print(np.argmax(array)) # 9 index max number
# print(np.sum(array, axis=0))



# 3-D массив құру
arr_3d = np.array([
    [[1, 2, 3],
     [4, 5, 6]],  # 0-шы қабат

    [[10, 20, 30],
     [40, 50, 60]]  # 1-ші қабат
])

# axis=0 бойынша қосу (Қабаттарды бір-біріне қосамыз)
# print(np.sum(arr_3d, axis=0))
# [[11 22 33]
#  [44 55 66]]

# print(np.sum(arr_3d, axis=1))
# [[ 5  7  9]
#  [50 70 90]]

print(np.sum(arr_3d, axis=2))
# [[  6  15]
#  [ 60 150]]