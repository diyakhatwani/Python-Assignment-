# import os 
# import msvcrt
# def primeNumber():
#     os.system("cls")
#     print("Prime Number Calculator --")
#     n=int(input("Enter Your Number--"))
#     c = 0
#     i = 2
#     while(i <= n):
#         if n % i == 0:
#             c = c + 1
#         i = i + 1
#     if c == 1:
#         print(f"\nNumber {n} is Prime Number\n")
#     else:
#         print(f"\nNumber {n} is Not Prime Number\n")

# def perfectNumber():
#     os.system("cls")
#     print("Perfect Number Calculator --")
#     n=int(input("Enter Your Number--"))
#     c = 0
#     i = 1
#     while(i <= (n // 2)):
#         if n % i == 0:
#             c = c + i
#         i = i + 1
#     if c == n:
#         print(f"\nNumber {n} is Perfect\n")
#     else:
#         print(f"\nNumber {n} is Not Perfect\n")

# def armstrongNumber():
#     os.system("cls")
#     print("Armstrong Number Calculator --")
#     n=int(input("Enter Your Number--"))
#     c = 0
#     tmp = n
#     while(n > 0):
#         c = c+((n % 10) ** (len(str(tmp))))
#         n = n // 10
#     if c == tmp:
#         print(f"\nNumber {tmp} is Armstrong Number\n")
#     else:
#         print(f"\nNumber {tmp} is Not Armstrong Number\n")

# def palindromeNumber():
#     os.system("cls")
#     print("Palindrome Number Calculator --")
#     n=int(input("Enter Your Number--"))
#     print(f"\nNumber {n} is Palindrome\n " if str(n) == (str(n)[::-1])else f"\nNumber {n} is Not Palindome")

# def MainModule():
#     os.system("cls")
#     print("Number Calculator -- ")
#     print("1.Prime Number")
#     print("2.Perfect Number")
#     print("3.Armstrong Number")
#     print("4.Palindrome Number")
#     print("5.Exit")
#     print("Enter Your Choice..")
#     c = msvcrt.getch().decode()
#     if c == "1":
#         primeNumber()
#     elif c == "2":
#         perfectNumber()
#     elif c == "3":
#         armstrongNumber()
#     elif c == "4":
#         palindromeNumber()
#     elif c == "5":
#         pass
#     print("\nDo You Want to Continue..Press 1 Else Any Key")
#     c = msvcrt.getch().decode()
#     if(c == "1"):
#         MainModule()
# MainModule()
    


def primeNumber():
    print("\n--- Prime Number Calculator ---")

    try:
        n = int(input("Enter your number: "))

        if n <= 1:
            print(f"{n} is not a Prime Number.")
            return

        is_prime = True

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                is_prime = False
                break

        if is_prime:
            print(f"{n} is a Prime Number.")
        else:
            print(f"{n} is not a Prime Number.")

    except ValueError:
        print("Please enter a valid integer.")


def perfectNumber():
    print("\n--- Perfect Number Calculator ---")

    try:
        n = int(input("Enter your number: "))

        if n <= 0:
            print("Please enter a positive number.")
            return

        total = 0

        for i in range(1, n // 2 + 1):
            if n % i == 0:
                total += i

        if total == n:
            print(f"{n} is a Perfect Number.")
        else:
            print(f"{n} is not a Perfect Number.")

    except ValueError:
        print("Please enter a valid integer.")


def armstrongNumber():
    print("\n--- Armstrong Number Calculator ---")

    try:
        n = int(input("Enter your number: "))

        if n < 0:
            print("Please enter a non-negative number.")
            return

        digits = str(n)
        power = len(digits)

        total = sum(int(digit) ** power for digit in digits)

        if total == n:
            print(f"{n} is an Armstrong Number.")
        else:
            print(f"{n} is not an Armstrong Number.")

    except ValueError:
        print("Please enter a valid integer.")


def palindromeNumber():
    print("\n--- Palindrome Number Calculator ---")

    try:
        n = int(input("Enter your number: "))

        if str(n) == str(n)[::-1]:
            print(f"{n} is a Palindrome Number.")
        else:
            print(f"{n} is not a Palindrome Number.")

    except ValueError:
        print("Please enter a valid integer.")


def MainModule():

    while True:
        print("\n================================")
        print("       NUMBER CALCULATOR")
        print("================================")

        print("1. Prime Number")
        print("2. Perfect Number")
        print("3. Armstrong Number")
        print("4. Palindrome Number")
        print("5. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":
            primeNumber()

        elif choice == "2":
            perfectNumber()

        elif choice == "3":
            armstrongNumber()

        elif choice == "4":
            palindromeNumber()

        elif choice == "5":
            print("\nThank you for using Number Calculator!")
            break

        else:
            print("\nInvalid choice! Please select 1 to 5.")

        again = input(
            "\nDo you want to continue? Press 1 for Yes, any other key for No: "
        ).strip()

        if again != "1":
            print("\nProgram Closed.")
            break


MainModule()

