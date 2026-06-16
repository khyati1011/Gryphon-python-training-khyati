#1
import numpy as np
a = [10,20,30,40,50]
print(a)

#2
import numpy as np
arr=np.array([5,10,15,20,25])
print(arr[0])
print(arr[-1])
print(arr[2])

#3
import numpy as np
arr=np.array([1,2,3,4,5])
arr[2]=100
print(arr)


#4
import numpy as np
arr= np.array([11,22,33,44,55])
print(len(arr))

#5
import numpy as np
arr = np.array([1,2,3,4,5])
for i in arr:
 print(i+10)

#6
import numpy as np
arr= np.array([2,4,6,8])
for i in arr:
     print(i*5)

#7
import numpy as np
a=np.array([1,2,3,4,5])
for i in a:
    print(i**2)

# #8
import numpy as np
marks=np.array([80,70,90,60,85])
print(marks.sum())

#9
import numpy as np
marks=np.array([80,70,90,60,85])
print(marks.mean())

#10
import numpy as np
arr=np.array([45,90,23,67,88])
print(arr.max())
print(arr.min())

# #11
a=([])
for i in range(10):
    a.append(0)
print(a)    

# #12
import numpy as np
a=([])
for i in range(9):
    a.append(1)
print(a)    
    
#13
import numpy as np
arr=np.arange(1,11)
print(arr)

#14
a=np.arange(2,21,2)
print(a)

#15
arr=np.array([[1 ,2], [3 ,4]])
print(arr)

#16
arr=np.array([[10,20,30],[40,50,60]])
print(arr[0][1])
print(arr[1][2])

#17
arr=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(arr.shape)

#18
marks=np.array([78,85,92,67,88])
print(marks.sum())
print(marks.mean())
print(marks.max())
print(marks.min())

#19
marks=np.array([78,85,92,67,88])
print(marks+5)

#20
marks=np.array([78,85,92,67,88])
for i in marks:
    if i>80:
        print(i)

#mini project
marks=np.array([78,85,92,67,88,95,72])
print(marks.sum())
print(marks.mean())
print(marks.max())
print(marks.min())
for i in marks:
    if i>80:
        print(i)

