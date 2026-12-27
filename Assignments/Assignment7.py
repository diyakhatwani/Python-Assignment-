l=[1,5,0,4,5,0,-1,0,7,-1]
print("Original List Elements -- \n")
print(l)
for i in range(0,len(l)):
    if l[i]==0:
        t=l[i]
        for j in range(i,len(l)-1):
             l[j] = l[j+1]
        l[len(l)-1] = t
print("\n After Shifting Zeroes to end ,elements are --\n")
print(l)