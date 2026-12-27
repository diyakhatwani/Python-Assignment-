import msvcrt as mv
stud_detail = {
    1:{"ID": 101 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    2:{"ID": 102 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    3:{"ID": 103 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    4:{"ID": 104 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    5:{"ID": 105 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    6:{"ID": 106 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    7:{"ID": 107 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    8:{"ID": 108 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    9:{"ID": 109 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    10:{"ID": 110 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    11:{"ID": 111 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67},
    12:{"ID": 112 , "name" :"harshita " , "class" : "BCA" , "PY" : 56 , "CG" : 77 , "AI" : 76 , "IOT" : 67}
}

def showDetails(stud_detail):
    print(f"Show Student Details Module")
    print("-" * 40)
    for i in stud_detail:
        print(f"{stud_detail[i]['ID']}{stud_detail[i]['name']} {stud_detail[i]['class']} {stud_detail[i]['PY']} {stud_detail[i]['CG']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']}")
        print("-" * 40)
def showDetailWithMore(stud_detail):
    print(f"Show Student Details Module")
    print("-" * 40)
    TOT = PER = 0
    for i in stud_detail:
        TOT = stud_detail[i]['PY'] + stud_detail[i]['CG'] + stud_detail[i]['AI'] + stud_detail[i]['IOT'] 
        PER = TOT/400 * 100
        DIV = "First" if PER >=60 else "Second" if PER >= 48 else "Third" if PER >= 36 else "Fail"
        print(f"{stud_detail[i]['ID']}{stud_detail[i]['name']} {stud_detail[i]['class']} {stud_detail[i]['PY']} {stud_detail[i]['CG']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']} {TOT} {PER}% {DIV}")
        print("-" * 40)

def showIndividual(stud_detail):
    print(f"Show individual Student Details Module")
    var = input("Enter Student Id for print student --- ")
    found = False
    print("-" * 40)
    TOT = PER = 0
    for i in stud_detail:
        if(stud_detail[i]['ID']) == int(var):
            TOT = stud_detail[i]['PY'] + stud_detail[i]['CG'] + stud_detail[i]['AI'] + stud_detail[i]['IOT'] 
            PER = TOT/400 * 100
            DIV = "First" if PER >=60 else "Second" if PER >= 48 else "Third" if PER >= 36 else "Fail"
            print(f"{stud_detail[i]['ID']}{stud_detail[i]['name']} {stud_detail[i]['class']} {stud_detail[i]['PY']} {stud_detail[i]['CG']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']} {TOT} {PER}% {DIV}")
            print("-" * 40)
            found = True
    if found == False:
        print("\n Data Not Found\n")

def showClassWise(stud_detail):
    print(f"Show Student Details Class Wise Module")
    var = input("Enter Student Class for print student --- ")
    found = False
    print("-" * 40)
    TOT = PER = 0
    for i in stud_detail:
        if(stud_detail[i]['class']) == var:
            TOT = stud_detail[i]['PY'] + stud_detail[i]['CG'] + stud_detail[i]['AI'] + stud_detail[i]['IOT'] 
            PER = TOT/400 * 100
            DIV = "First" if PER >=60 else "Second" if PER >= 48 else "Third" if PER >= 36 else "Fail"
            print(f"{stud_detail[i]['ID']}{stud_detail[i]['name']} {stud_detail[i]['class']} {stud_detail[i]['PY']} {stud_detail[i]['CG']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']} {TOT} {PER}% {DIV}")
            print("-" * 40)
            found = True
    if found == False:
        print("\n Data Not Found\n")
def MainModule():
    import os
    os.system("cls")
    print("Dictionary Operations -- \n")
    print("1. Show All details of student")
    print("2. Show all details with percentage, total and division")
    print("3. Show individual student details")
    print("4. Show class wise student details.")
    c = mv.getch().decode()
    if c == '1' :
        showDetails(stud_detail)
    elif c == '2':
        showDetailWithMore(stud_detail)
    elif c == '3':
        showIndividual(stud_detail)
    elif c == '4':
        showClassWise(stud_detail)
    print("\n\nDo you want to continue press 1 or else any key...")
    c = mv.getch().decode()
    if c == '1': 
        MainModule()
MainModule()

    
