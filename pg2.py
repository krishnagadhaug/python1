l=[1,1,2,3,4,5,7]
new=[]
count=0
for i in l:
    if i not in new and count(i)%2!=0:
            new.append(i)
print(new)

for i in range (len(digits)-1,-1,-1):
    if digits[i]==9:
        digits[i]=0
    else:
        digits[i]+=1
        return digits
    return[i]+digits