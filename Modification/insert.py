# np.insert(array,index, value, axis=None)
# array-original array
# index-
# value-
# axis -
# axis = 0, row-wise
# axis = 1, column wise

import numpy as np

arr=np.array([10,20,30,40,50,60,70,80])
print(len(arr))
new_arr = np.insert(arr,2, 100)
print(new_arr)
print(len(new_arr))


# Insert in a 2d array
arr=np.array([[1,2],[3,4]])

# Insert a new Row at index 1
new_arr_2d=np.insert(arr, 1, [5,6], axis=0)
print(new_arr_2d)