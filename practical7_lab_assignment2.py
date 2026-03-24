balance = float(input())

def show_balance():
    print(balance)

def deposit():
    global balance
    amount = float(input())
    balance += amount
    print(balance)

def withdraw():
    global balance
    amount = float(input())
    if amount <= balance:
        balance -= amount
        print(balance)
    else:
        print("Insufficient Balance")

while True:
    print("1 Display Balance")
    print("2 Deposit")
    print("3 Withdraw")
    print("4 Exit")

    choice = int(input())

    if choice == 1:
        show_balance()
    elif choice == 2:
        deposit()
    elif choice == 3:
        withdraw()
    elif choice == 4:
        break