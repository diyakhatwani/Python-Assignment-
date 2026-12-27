import msvcrt as mv
import os 
def findcharacterposition():
    s = "Hrashita jangid"
    t = s.upper()
    j = 0
    dis = []
    for i in t:
        if(ord(i) >= 65 and ord(i) <= 90):
            print(f"{s[j]} --- {ord(i)-64}")
        else:
            dis.append(i)
        j = j+1

    print(f"\n\nDiscard letters of the string are --{dis}")

def printAstrickOncharacterposition():
    s = "Hrashita jangid"
    t = s.upper()
    j = 0
    dis = []
    for i in t:
        if(ord(i) >= 65 and ord(i) <= 90):
            print(f"{s[j]} --- {ord(i)-64} --- {' '*(ord(i) - 65)}*")
        else:
            dis.append(i)
        j = j+1

    print(f"\n\nDiscard letters of the string are --{dis}")

def sumofcharacterPosition():
    s = "Hrashita jangid"
    t = s.upper()
    j = 0
    sum = 0
    dis = []
    for i in t:
        if(ord(i) >= 65 and ord(i) <= 90):
            print(f"{s[j]} --- {ord(i)-64:^3}")
            sum+= (ord(i)-64)
        else:
            dis.append(i)
        j = j+1

    print(f"\n\nSum of letters of the string are --{sum}")
 
def vowelsinstring():
    s = "Hrashita jangid"
    t = s.upper()
    print(f"String is -- {s}\n")    
    vow = ['A','E','I','O','U']

    for i in vow:
        print(f"{i} --> {t.count(i)}" )

def MainModule():
    import os
    os.system("cls")
    print("String  Operations -- \n")
    print("1. Find alphabetic position of each letter available in string")
    print("2. Print as-trick sign in front of each character.")
    print("3. Print sum of each character alphabetic position")
    print("4. Count all vowels available in string")
    c = mv.getch().decode()
    if c == '1' :
        findcharacterposition()
    elif c == '2':
        printAstrickOncharacterposition()
    elif c == '3':
        sumofcharacterPosition()
    elif c == '4':
        vowelsinstring()
    print("\n\nDo you want to continue press 1 or else any key...")
    c = mv.getch().decode()
    if c == '1': 
        MainModule()
MainModule()

    
