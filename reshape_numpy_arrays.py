import numpy
import numpy as np

array = numpy.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

array = array.reshape(2,3,2)
array2 = array.reshape(1,-1)
# array = array.reshape(rows, columns)
#
# print(array.shape)

# print(array)
print(array2)
