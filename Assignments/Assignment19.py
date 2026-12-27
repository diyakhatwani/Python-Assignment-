import random
def generateRandomPassword(length):
    CA="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    SA="abcdefghijklmnopqrstuvwxyz"
    DG="0123456789"
    SS="@#$%!*_"
    character=CA+SA+DG+SS
    password="".join(random.choice(character) for i in range(length))
    return password

length = int(input("Enter a limit for password -- "))
print(f"Random Password is -- {generateRandomPassword(length)}")