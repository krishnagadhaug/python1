l=[1,2,3,4,5,6,7]
temp=l[0]
for i in range(len(l)-1):
    l[i]=l[i+1]
l[-1]=temp
print(l)


# to rotate 2 digits


l=[1,2,3,4,5,6,7]
temp=l[0]
temp2=l[1]
for i in range(len(l)-2):
    l[i]=l[i+2]
l[-1]=temp2
l[-2]=temp


print(l)
