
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
        print("\n--- Prime Number Calculator ---")
        try:
            n = int(input("Enter your number: "))
            if n <= 1:
                print(f"{n} is not a Prime Number.")
            else:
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

    elif choice == "2":
        print("\n--- Perfect Number Calculator ---")
        try:
            n = int(input("Enter your number: "))
            if n <= 0:
                print("Please enter a positive number.")
            else:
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

    elif choice == "3":
        print("\n--- Armstrong Number Calculator ---")
        try:
            n = int(input("Enter your number: "))
            if n < 0:
                print("Please enter a non-negative number.")
            else:
                digits = str(n)
                power = len(digits)
                total = sum(int(digit) ** power for digit in digits)

                if total == n:
                    print(f"{n} is an Armstrong Number.")
                else:
                    print(f"{n} is not an Armstrong Number.")
        except ValueError:
            print("Please enter a valid integer.")

    elif choice == "4":
        print("\n--- Palindrome Number Calculator ---")
        try:
            n = int(input("Enter your number: "))
            if str(n) == str(n)[::-1]:
                print(f"{n} is a Palindrome Number.")
            else:
                print(f"{n} is not a Palindrome Number.")
        except ValueError:
            print("Please enter a valid integer.")

    elif choice == "5":
        print("\nThank you for using Number Calculator!")
        break

    else:
        print("\nInvalid choice! Please select 1 to 5.")
        continue

    again = input(
        "\nDo you want to continue? Press 1 for Yes, any other key for No: "
    ).strip()

    if again != "1":
        print("\nProgram Closed.")
        break
