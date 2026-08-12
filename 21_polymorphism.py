'''class Student:
    def __init__(self,name):
        self.name=name
    def display(self):
        print("Name of the student:",self.name)
class Subject(Student):
    def display(self):
        print("the name of the subject:")
class College(Student):
    def display(self):
        print("The name of the college:")
student=[Subject(),College()]
'''


'''
class Math:
    def add():
        a=int(input("Enter the value 1:"))
        b=int(input("Enter the value 2:"))
        print(a+b)
    def sub():
        a=int(input("Enter the value 1:"))
        b=int(input("Enter the value 2:"))
        print(a-b)
class Words:
    def add():
        w1=input("Enter word 1:")
        w2=input("Enter word 2:")
        print(w1+w2)
Math.sub()
Math.add()
Words.add()
'''


'''
class Calculate:
    def add(self,a,b=0,c=0,d=0):
        return a+b+c+d
s=Calculate()
s.add(5)
s.add(5,6)
s.add(5,6,7)
s.add(5,6,7,8)
'''


#Program 1
'''
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def disp(self):
        print("Name=",self.name)
        print("Age:",self.age)
class Doctor(Person):
    def __init__(self,name,age,fee,specialization):
        super().__init__(name,age)
        self.specialization=specialization
    def disp(self):
        print("Doctor details")
        super().disp()
        print("Fee of the doctor:",self.fee)
        print("Specialization=",self.specialization)
class Patient(Person):
    def __init__(self,name,age,disease,roomnumber):
        super().__init__(name,age)
        self.disease=disease
        self.roomnumber=roomnumber
    def disp(self):
        print("Patient details")
        super().disp()
        print("Disease",self.disease)
        print("Roon number:",self.roomnumber)
'''