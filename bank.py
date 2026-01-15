def check_pin(stored_pin, entered_pin):
    return stored_pin == entered_pin


stored_pin = 1234
attempts = 3

while attempts > 0:
    entered_pin = int(input("Enter your PIN: "))

    if check_pin(stored_pin, entered_pin):
        print("Login successful")
        break
    else:
        attempts -= 1
        print("Wrong PIN. Try again.")

if attempts == 0:
    print("Too many attempts. Account locked.")
    exit()

balance = 0

while True:
    print("\n--- MENU ---")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Your balance is:", balance)

    elif choice == "2":
        amount = int(input("Enter amount to deposit: "))
        balance += amount
        print("Deposit successful.")

    elif choice == "3":
        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    elif choice == "4":
        print("Thank you for using the bank.")
        break

    else:
        print("Invalid option. Try again.")
