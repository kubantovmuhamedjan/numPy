import numpy as np

array = np.array([[['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                  [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                  [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]])
#
# print(array.ndim)
# print(array.shape)

# print(array[2][1][1])

word = array[0, 0, 0] + array[2,0,1] + array[2,0,2]
print(word)
