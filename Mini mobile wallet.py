balance = 5000

print("Welcome to your wallet")

history = []
while True:
    print("1. Check balance")
    print("2. Send Money")
    print("3. Transaction history")
    print("4. Exit")
    choice = input("Choose an option: ")
    

    if choice == "1":
        print("Your balance is", balance)
    elif choice == "2":
        number = input("Recipient's number:")
        if len(number) != 9 or not number.isdigit():
            print("Please enter a valid number")
        else:
            print("Send Money")
            try:
                amount = int(input("how much do you want to send? "))
            except ValueError:
                print("Please enter numbers only.")
            else:
                if amount <= 0:
                    print("Enter correct amount")
                elif amount <= balance:
                    print("Send", amount, "to", number, "?")
                    answer = input("Type yes or no: ").strip().lower()
                    if answer == "yes":
                        balance = balance - amount
                        print(f"You have sent {amount} to {number}. Your balance is {balance}")
                        history.append(f"{amount} to {number}")
                    else:
                        print(f"Your transaction of {amount} to {number} has been cancelled.")
                else:
                    print("Insufficient balance")
    elif choice == "3":
        if len(history) == 0:
            print("Nothing to see yet! Kindly make your first transaction.")
        else:
            for item in history:
                print("You sent", item)
    elif choice == "4":
        print("Goodbye")
        break
    else:
        print("That's not an option. Please choose 1, 2, 3, or 4")
