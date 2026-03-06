# ndim => number of dimension
import numpy as np

arr=np.array([[[[1,2,4],[5,6,7]]]])

print(arr.ndim)

# To check type of data
arr = np.array([12,323,4,322,3232,65.5])
print(arr.dtype)

# To change the datatype

arr1=np.array([1.2, 2.5, 3.8])
int_arr=arr1.astype(int)
print(int_arr)
print(int_arr.dtype)

# Aggregation function kisi data se summary nikalana
#
# np.sum(array)-adds all element
# np.mean(array)-average
# np.min(array)-minimum value de dega
# np.max(array)-maximum value de dega
# np.std(array)-standard deviation
# np.var(arr)-for variant