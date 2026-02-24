balance = 3000

while True:
    print("\n========= ATM SERVICES =========")
    print("1. Balance")
    print("2. Cash Deposit")
    print("3. Cash Withdrawal")
    print("4. Fund Transfer")
    print("5. Exit")
    print("================================")

    choice = int(input("Enter your choice (1-5): "))

    if choice == 1:
        print("Your current balance is: ₹", balance)

    elif choice == 2:
        amount = int(input("Enter amount to deposit: ₹ "))
        if amount > 0:
            balance += amount
            print("Deposit successful!")
            print("Updated balance: ₹", balance)
        else:
            print("Invalid amount")

    elif choice == 3:
        amount = int(input("Enter amount to withdraw: ₹ "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print("Please collect your cash ")
            print("Remaining balance: ₹", balance)
        else:
            print("Insufficient balance or invalid amount")

    elif choice == 4:
        amount = int(input("Enter amount to transfer: ₹ "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print("Fund transfer successful!")
            print("Remaining balance: ₹", balance)
        else:
            print("Insufficient balance or invalid amount")

    elif choice == 5:
        print("Thank you for using ATM")
        break

    else:
        print("Invalid choice! Please try again.")