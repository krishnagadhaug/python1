



l=[2,4,6,1,3]
max=0
slarge=0
for i in l:
    if i> max:
        slarge=max
        max=i
    elif i>slarge and i!=max:
        slarge=i
print(slarge)
