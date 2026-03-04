# numpy is numerical python
#handle large numbers, large data sets, perform advanced matehmatical datasets
#list vs numpy     small data, large data, 
#mixed type data, not
#heavy maths cant handle, can handle huge data

import numpy as np
list = [1,2,3,4,5]
print(list)

array_data=np.array([2,3,4,5,6,7])
print(type(array_data))

list_data=[1,2,"strings",67]
print(list_data)

#in numpy for strings it will convert to string but if u add float and int together it converts arr to float
#converts entire array to single data type

numpy_array=np.array([1,2,4,5,5.0,6], dtype=int)
print(numpy_array)

numpy_arr=np.array([[1,2,"strings",67]])
print(numpy_arr)
print("-------------------------------------")
#numpy arrays
arr_1d=np.array([1,2,3,4,5])
print(arr_1d)
print(arr_1d.shape) #only colums telling because row toh 1 hi hai

arr_2d=np.array([[1,2,3],[4,5,6]])
print(arr_2d)
print(arr_2d.shape) #(rows,columns)

arr_3d=np.array([[[1,2],[4,5]],
                 [[7,8],[10,11]]])
print(arr_3d)
print(arr_3d.shape) #(blocks,rows,columns)
print("------------------------------------")

#creating arrays from python lists
#creating arrays from python list of list means 2d array
arrr=np.array([1,2,3,4,5])
print(arrr)

print("--------------------------------------")
#built in functions

#zero arrays
zeros_array=np.zeros((2,3))
print(zeros_array)


#ones arrays
ones_array=np.ones((2,3))
print(ones_array)

#constant/full arrays
constant_array=np.full((2,3),5)
print(constant_array)

#identity matrix  diagonally hi baithne chahiye
identity_arr=np.eye(4) #or np.eye(4,4)
print(identity_arr)

#range array
range_array=np.arange(0,10,2)
print(range_array)

#linspace array
linspace_array=np.linspace(0,10,5)
print(linspace_array)