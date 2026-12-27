l = [5,7,3,2,1]
o = [0,0,0,0,0]
m =  max(l)
print(l)
print("-" * (len(l)*3))
for i in range(1,m+1):
    d=0
    for j in range(0,len(l)):
        print(str(i) + "" if i<=l[j] else " ", end="  ")
        o[j] = o[j] + i if i <= l[j] else o[j]
    print()
print("-" * (len(l) *3))
print(o)
 
print()
l=[1,2,4,5,3,6]
m = max(l)
print(l)
for i in range(1,m+1):
    for j in range(len(l)):
        print("X" if i>(m-l[j]) else " ",end="  ")
    print()