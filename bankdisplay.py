name = input("Enter your name: ")
balance = 5000
print("\nWelcome", name)
print("1. Check Balance")
print("2. Deposit")
print("3. Withdraw")
p= int(input("pan number:"))
ch = int(input("Enter your choice: "))
print("enter your pan number:" ,p)
if ch == 1:
    print("Your balance is:", balance)
elif ch == 2:
    d = float(input("Enter deposit amount: "))
    balance = balance + d
    print("Amount deposited successfully!")
    print("Your current balance is:", balance)
elif ch == 3:
    w = float(input("Enter withdrawal amount: "))
    if w <= balance:
        balance = balance - w
        print("Amount withdrawn successfully!")
        print("your current balance is:", balance)
    else:
        print("insufficient balance!")
else:
    print("invalid choice")
