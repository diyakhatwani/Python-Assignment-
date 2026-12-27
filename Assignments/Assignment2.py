import os
import msvcrt
n = None
while(True):
    os.system("cls")
    n= int(input("Enter a 5 digit No --- "))
    if len(str(n))!=5:
        print("You enter wrong input please Reenter")
        msvcrt.getch()
    else:
        break
s=tmp=n
while(True):
    n=s
    s=0 
    while(n>0):
        s=s+(n%10)
        n=n//10
    if len(str(s)) == 1:
        break
print(f"Sum of {tmp}  digits are --- {s}")