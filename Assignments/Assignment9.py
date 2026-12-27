l=[1,2,3,4,5,6,7,8,9,10]
print("original List -- \n")
print(l)
k = 4
for i in range(1,k+1):
    t=l[0]
    for j in range(0,len(l)-1):
        l[j]=l[j+1]
    l[len(l)-1]=t

print("After Reverse K Elements in Reverse Order List Is -- \n")
print(l)