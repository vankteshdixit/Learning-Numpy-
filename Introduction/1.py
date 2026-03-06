import numpy as np
from numpy.ma.core import identity

filled_ones=np.ones((2,3))
print(filled_ones)

filled_zeros=np.zeros((2,3))
print(filled_zeros)

filled_Array=np.full((2,2), 6)
print(filled_Array)

arr=np.arange(1,32,2)
print(arr)


# Identity matrices

identity_matrix = np.eye(3)
print(identity_matrix)
