import numpy as np

r,c=map(int,input().split())
element=[]
for i in range(r):
	c1=map(int,input().split())
	element.extend(c1)
arr=np.array(element).reshape(r,c)
print(arr)
n=np.ndim(arr)
print(n)
n1=np.shape(arr)
print(n1)
print(np.size(arr))
