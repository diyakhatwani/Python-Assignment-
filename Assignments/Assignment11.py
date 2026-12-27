import msvcrt as mv 
import os
import re 

def emailvalidator():
    os.system("cls")
    print("Regex Email Validator Module---")
    data=input("Enter Mail Id to check -- ")
    if re.match(r"\w+@+\w+\.+\w+",data):
        print(f"Email {data} is valild Email ID")
    else:
        print(f"Email {data} is not valid Email ID")


def mobileNumbervalidator():
    os.system("cls")
    print(" Regex Mobile Number Validator Module---")
    data=input("Enter Mobile Number with country code to check -- ")
    if re.match(r"^\+[1-9]+\-\d{10}$",data):
        print(f"Phone number {data} is Valid Phone Number")
    else:
        print(f"Phone nuber {data} is not a valid number")

def PasswordValidator():
    os.system("cls")
    print(" Regex Perfect Password Validator Module---")
    data=input("Enter Password to check -- ")
    if re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[@#$%&_])[a-zA-Z0-9@#$%&_]{8,}$",data):
        print(f"Password {data} is Valid Password")
    else:
        print(f"Password {data} is not a valid Password")



def MainModule():
    os.system("cls")
    print("Regex Expresssion Checker Module")
    print("1. Email Validator")
    print("2. Phone Number with country Code Validator ")
    print("3. Password Validator")
    print("4. Exit")
    c=mv.getch().decode().lower()
    if c == '1':
        emailvalidator()
    elif c == '2':
        mobileNumbervalidator()
    elif c == '3':
        PasswordValidator() 
    elif c == '4':
        pass
    print("Do you want to continue --- press 1 else any key")
    c= mv.getch().decode().lower()
    if c == "1":
        MainModule()

MainModule()