def pin():
    pin="1234"
    count=0
    guess=""
    count_limit=3
    while guess!=pin and count_limit>count:
        try:
            guess=int(input("Enter pin"))
            count+=1
        except ValueError:
            print("Enter a number")
            count+=1
            continue
        if guess==pin:
            print("Login Successfull")
            return True
    print("Account locked.Too many attempts")
    return False
def check_balance(balance):
    print("Your current balance is ",balance)
def deposite(balance):
    try:
        amount=float(input("Enter amount:"))
    except ValueError:
        print("Enter a number")
        return balance
    if amount>0:
        balance+=amount
        print(amount, "deposited successfully.The balance amount is ",balance)
    else:
        print("Invalid amount")
    return balance
def withdraw(balance):
    try:
        amount=float(input("Enter amount:"))
    except ValueError:
        print("Enter a number")
        return balance
    if amount<=0:
        print("Invalid amount")
    elif amount>balance:
        print("Insufficient amount")
    else:
        balance-=amount
        print(amount," withdraw successfully.The balance amount is ",balance)
    return balance
def main():
    balance=2000.00
    if pin():
        while True:
            print("---ATM---")
            print("1)check balance")
            print("2)deposit")
            print("3)withdraw")
            print("4)Exit")
            choice=input("Choose (1-4)")
            if  choice=="1":
                check_balance(balance)
            elif choice=="2":
                balance=deposite(balance)
            elif choice=="3":
                balance=withdraw(balance)
            elif choice=="4":
                print("Thank you")
                break
            else:
                print("Invalid choice.Choose from 1to4")
main()
