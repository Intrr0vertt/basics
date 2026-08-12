'''
class Student:
    def __init__(self, name, roll_number,degree,mark1, mark2, mark3):
        self.name = name
        self.roll_number = roll_number
        self.degree = degree
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3
    def display(self):
        print("Name of the student: ", self.name)
        print("Roll number of the student: ", self.roll_number)
        print("Degree persuing: ", self.degree)
        print("Marks in 3 subjects: ", self.mark1, self.mark2, self.mark3)
s1=Student("Rehman", 145, "B.Tech",99,80,77)
s2=Student("Charan",184,"B.Tech",77,33,55)
s1.display()
s2.display()
'''


'''
class Student:
    def __init__(self, name, roll_number,degree,mark1, mark2, mark3, ):
        self.name = name
        self.roll_number = roll_number
        self.degree = degree
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3
    def display(self):
        print("Name of the student: ", self.name)
        print("Roll number of the student: ", self.roll_number)
        print("Degree persuing: ", self.degree)
        print("Marks in 3 subjects: ", self.mark1, self.mark2, self.mark3)
        print("Average marks: ", self.cal_average())
    def cal_average(self):
        av=(self.mark1 + self.mark2 + self.mark3)/3
        return av
    
n=int(input("Enter the number of students: "))
students=[]
for i in range(n):
    name=input("Enter the name:")
    roll_number=int(input("Enter the roll number:"))
    degree=input("Enter degree persuing:")
    mark1=float(input("Enter the marks:"))
    mark2=float(input("Enter the marks:"))
    mark3=float(input("Enter the marks:"))
    s=Student(name, roll_number, degree, mark1, mark2, mark3)
    students.append(s)
for student in students:
    student.display()
    student.cal_average()
'''


#Banking system using classes and objects
'''
class Bank:
    def __init__(self, name, password, balance):
        self.name = name
        self.password = password
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited successfully")
        print("Current balance: ", self.balance)
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Amount withdrawn successfully")
            print("Current balance: ", self.balance)
    def display(self):
        print("Name: ", self.name)
        print("Balance: ", self.balance)
n=int(input("Enter the number of customers: "))
customers=[]
for i in range(n):
    name=input("Enter the name:")
    password=input("Enter the password:")
    balance=float(input("Enter the balance:"))
    c=Bank(name, password, balance)
    customers.append(c)
for i in customers:
    i.display()
    choice=int(input("Enter 1 for deposit, 2 for withdraw: "))
    if choice==1:
        amount=float(input("Enter the amount to deposit: "))
        i.deposit(amount)
    elif choice==2:
        amount=float(input("Enter the amount to withdraw: "))
        i.withdraw(amount)
    else:
        print("Invalid choice")
'''


