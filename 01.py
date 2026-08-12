# a=input("enter the student name:")
# b=int(input("enter usn:"))
# c=float(input("marks 1:"))
# d=float(input("marks 2:"))
# e=float(input("marks 3:"))
# avg=(c+d+e)/3
# print(avg)

'''
print("-------Banking System-------")
print("1.Deposit\n2.Withdraw\n3.Balance Enquiry\n4.Exit")
balance=100000
a=int(input("Enter your choice:"))
while(a!=4):
    match(a):
        case 1:
            amount=float(input("Enter amount to deposit:"))
            balance+=amount
            print("Amount deposited successfully")
            print("Your balance is:",balance)
        case 2:
            amount=float(input("Enter amount to withdraw:"))
            if(amount>balance):
                print("Insufficient balance")
            else:
                balance-=amount
                print("Amount withdrawn successfully")
                print("Your balance is:",balance)
        case 3:
            print("Your balance is:",balance)
        case _:
            print("Invalid choice")
    a=int(input("Enter your choice:"))

'''