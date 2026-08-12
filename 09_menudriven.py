'''

u="Abc"
p=1234
bal=200000
user=input("Enter the username:")
pin=int(input("Enter pin number:"))
if(user==u)and(pin==p):
    print("Login Successful")
    print("---Welcome CASH IN BANK---")

if(user==u)and(pin==p):
    print("1.Deposit\n2.Withdraw\n3.Balance\n")
    ch=int(input("Choice:"))
    if(ch==1):
        a=int(input("Enter the deposit amount:"))
        bal=bal+a
        print("Updated balance:",bal)
    if(ch==2):
        b=int(input("Enter the withdrawal amount:"))
        bal=bal-b
        print("Updated balance:",bal)
    if(ch==3):
        print("Current balance:",bal)
else:
    print("Invalid choice")

'''

'''

name=input("Enter the name:")
age=int(input("Enter age:"))
sal=float(input("Enter your salary:"))
cs=int(input("Enter credit score:"))
loan=int(input("Enter the loan amount:"))
if(age>=21):
    if(cs>700):
        if(sal>=(sal/2)):
            print("Eligible")
            t=int(input("enter the tenure:"))
            if(cs>=750):
                print("interest is 8%")
                mm=(loan*t*0.08)
                tot=loan+mm
                print("Total loan amt:",tot)

            if(cs==700)or(cs<=749):
                print("interest is 10%")    
                mm=(loan*t*0.1)
                tot=loan+mm
                print("Total loan amt:",tot)
else:
    print("Not eligible")

'''

# COMBINATION OF ATM AND LOAN

u="Rehman"
p=1234
bal=200000
user=input("Enter the username:")
pin=int(input("Enter pin number:"))
if(user==u)and(pin==p):
    print("Login Successful")
    print("---Welcome CASH IN BANK---")

if(user==u)and(pin==p):
    print("1.Deposit\n2.Withdraw\n3.Balance\n4.Loan")
    ch=int(input("Choice:"))
    if(ch==1):
        a=int(input("Enter the deposit amount:"))
        bal=bal+a
        print("Updated balance:",bal)
    if(ch==2):
        b=int(input("Enter the withdrawal amount:"))
        bal=bal-b
        print("Updated balance:",bal)
    if(ch==3):
        print("Current balance:",bal)
    if(ch==4):
        print("LOAN ELIGIBILITY CHECK")
        #name=input("Enter the name:")
        age=int(input("Enter age:"))
        sal=float(input("Enter your salary:"))
        cs=int(input("Enter credit score:"))
        loan=int(input("Enter the loan amount:"))
        if(age>=21):
            if(cs>700):
                if(sal>=(sal/2)):
                    print("Eligible")
                    t=int(input("enter the tenure:"))
                    if(cs>=750):
                        print("interest is 8%")
                        mm=(loan*t*0.08)
                        tot=loan+mm
                        print("Total loan amt:",tot)

                    if(cs==700)or(cs<=749):
                        print("interest is 10%")    
                        mm=(loan*t*0.1)
                        tot=loan+mm
                        print("Total loan amt:",tot)
        else:
            print("Not eligible")
else:
    print("Invalid choice")
