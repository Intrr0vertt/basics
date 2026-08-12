'''
import os
if os.path.exists("pythonfilehandling.txt"):
    print("found")
else:
    print("not found")
'''

# file=open("filename","mode")
'''
file=open("pythonfilehandling.txt","r")
content=file.read()
print(content)
file.close()

file=open("pythonfilehandling.txt","w")
file.write("Python is easy to learn")
file.close()
'''
'''
file=open("pythonfilehandling.txt","a")
file.write("second line")
file.close()
'''

'''
with open("programfile.txt","w") as file:
    name=input("Enter the name:")
    age=input("Enter the age:")
    file.write(name+","+age)
    file.close()
'''

'''
c=1
while c==1:
    with open("programfile.txt","a") as file:
        name=input("Enter the name:")
        age=input("Enter the age:")
        file.write(name+","+age+"\n")
        file.close()
    c=int(input("Enter 1 to take more inputs and 0 to stop"))
'''

'''
global balance
acc_name=input("Enter the name:")
acc_num=input("Enter the account number:")
balance=float(input("Enter the balance:"))
age=input("Enter the age:")
salary=float(input("Enter salary:"))
def deposit():
    global balance
    amt=float(input("Enter the amount for deposit:"))
    balance=balance+amt
def withdraw():
    global balance
    amt=float(input("Enter the amount for withdraw:"))
    if amt<balance:
        balance=balance-amt
    else:
        print("Insufficient balance")
with open("programfile.txt","a") as file:
    file.write("Name:"+acc_name+"\n")
    file.write("Account Number:"+acc_num+"\n")
    file.write("Age:"+age+"\n")
    file.write("Balance:"+str(balance)+"\n")
    file.write("Salary:"+str(salary)+"\n")
c=int(input("Enter 1 for withdraw and 2 for deposit:"))
if c==1:
    with open("programfile.txt","a") as file:
        file.write("action:withdrawal"+"\n")
        withdraw()
        file.write("Balance now:"+str(balance)+"\n")
else:
    with open("programfile.txt","a") as file:
        file.write("action:deposit"+"\n")
        deposit()
        file.write("Balance now:"+str(balance)+"\n")
file.close()
'''

'''
global total_bill
guest_name = input("Enter guest name: ")
room_no = input("Enter room number: ")
total_bill = float(input("Enter total bill amount: "))
def add_charge():
    global total_bill
    amt = float(input("Enter extra service charge: "))
    total_bill = total_bill + amt
def make_payment():
    global total_bill
    amt = float(input("Enter payment amount: "))
    if amt <= total_bill:
        total_bill = total_bill - amt
    else:
        print("Payment exceeds bill amount")
with open("hotel.txt", "a") as file:
    file.write("Guest Name: " + guest_name + "\n")
    file.write("Room No: " + room_no + "\n")
    file.write("Initial Bill: " + str(total_bill) + "\n")
c = int(input("Enter 1 to add charge and 2 to make payment: "))
if c == 1:
    with open("hotel.txt", "a") as file:
        file.write("Action: Add Charge\n")
        add_charge()
        file.write("Updated Bill: " + str(total_bill) + "\n")
else:
    with open("hotel.txt", "a") as file:
        file.write("Action: Payment\n")
        make_payment()
        file.write("Remaining Bill: " + str(total_bill) + "\n")
file.close()
'''

'''
global total_bill
patient_name = input("Enter patient name: ")
patient_id = input("Enter patient ID: ")
total_bill = float(input("Enter initial treatment bill amount: "))
def add_charge():
    global total_bill
    amt = float(input("Enter additional treatment/service charge: "))
    total_bill = total_bill + amt
def make_payment():
    global total_bill
    amt = float(input("Enter payment amount: "))
    if amt <= total_bill:
        total_bill = total_bill - amt
    else:
        print("Payment exceeds bill amount")
with open("hospital.txt", "a") as file:
    file.write("Patient Name: " + patient_name + "\n")
    file.write("Patient ID: " + patient_id + "\n")
    file.write("Initial Bill: " + str(total_bill) + "\n")
c = int(input("Enter 1 to add charge and 2 to make payment: "))
if c == 1:
    with open("hospital.txt", "a") as file:
        file.write("Action: Add Charge\n")
        add_charge()
        file.write("Updated Bill: " + str(total_bill) + "\n")
else:
    with open("hospital.txt", "a") as file:
        file.write("Action: Payment\n")
        make_payment()
        file.write("Remaining Bill: " + str(total_bill) + "\n")
file.close()
'''


'''
searchtext=input("Enter the text to search in the file ")
with open("sentence.txt","r") as file:
    for line in file:
        if searchtext in line:
            print("found in line:",line)
'''


