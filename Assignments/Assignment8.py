s = "Hello my name is Diya khatwani "
print("Original String --\n")
print(s)
print("\nReverse All Words Available in their Position with Predefine functions--\n")
t = s.split(" ")
s2=[]
for i in t:
    s1=list(i)
    s1=reversed(s1)
    s2.append("".join(s1))
revString = " ".join(s2)
print(f"\nString is -- {revString}\n")

print("\nReverse All Words Available in their Position without Predefine functions--\n")
t = s.split(" ")
s2=[]
for i in range(len(t)):
    t[i]=t[i][::-1]
revString = " ".join(t)
print(f"\nString is -- {revString}\n")

