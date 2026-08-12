#Single level inheritance
'''
class Student:
    def __init__(self,name):
        self.name=name
    def disp(self):
        print("Name of Student is ",self.name)
class Sturoll(Student):
    def __init__(self,name,rollnum):
        super().__init__(name)             #using super() keyword we are linking parent and child class
        self.rollnum=rollnum
    def show(self):
        print("The roll number of the student is:",self.rollnum)
s1=Sturoll("Rehman",145)
s1.disp()
s1.show()
'''


#Multi level Inheritance
'''
class Student:
    def __init__(self,name):
        
        self.name=name
    def disp(self):
        print("Name of Student is ",self.name)
class Sturoll(Student):
    def __init__(self,name,rollnum):
        super().__init__(name) 
        self.rollnum=rollnum
    def show(self):
        print("The roll number of the student is:",self.rollnum)
class Stumarks(Sturoll):
    def __init__(self,name,rollnum,mark1,mark2):
        super().__init__(name,rollnum)
        self.mark1=mark1
        self.mark2=mark2
    def calc(self):
        avg=(self.mark1+self.mark2)/2
        print("Average=",avg)
s1=Stumarks("Rehman",145,99,87)
s1.disp()
s1.show()
s1.calc()
'''


#Multiple Inheritance
'''
class Student:
    def __init__(self,name):
        self.name=name
    def disp(self):
        print("Name of Student is ",self.name)
class Sturoll:
    def __init__(self,rollnum):
        self.rollnum=rollnum
    def show(self):
        print("The roll number of the student is:",self.rollnum)
class Stumarks(Student,Sturoll):
    def __init__(self,name,rollnum,mark1,mark2):
        Student.__init__(self,name)
        Sturoll.__init__(self,rollnum)
        self.mark1=mark1
        self.mark2=mark2
    def calc(self):
        avg=(self.mark1+self.mark2)/2
        print("Average=",avg)
s1=Stumarks("Rehman",145,99,87)
s1.disp()
s1.show()
s1.calc()
'''


#Heierarchical Inheritance
'''
class Student:
    def __init__(self,name):
        self.name=name
    def disp(self):
        print("Name of Student is ",self.name)
class Sturoll(Student):
    def __init__(self,name,rollnum):
        super().__init__(name) 
        self.rollnum=rollnum
    def show(self):
        print("The roll number of the student is:",self.rollnum)
class Stumarks(Student):
    def __init__(self,name,mark1,mark2):
        super().__init__(name)
        self.mark1=mark1
        self.mark2=mark2
    def calc(self):
        avg=(self.mark1+self.mark2)/2
        print("Average=",avg)
s1=Sturoll("Rehman",145)
s2=Stumarks("Charan",99,87)
s1.disp()
s1.show()
s2.disp()
s2.calc()
'''


#Program 1
'''
class Person:
    def __init__(self,name,age,desg):
        self.name=name
        self.age=age
        self.desg=desg
    def disp(self):
        print("Employee Name:",self.name)
        print("Employee Age:",self.age)
        print("Designation:",self.desg)
class Salary(Person):
    def __init__(self,name,age,desg,monsal):
        super().__init__(name,age,desg)
        self.monsal=monsal
    def calc(self):
        hra=0.2*self.monsal
        da=0.1*self.monsal
        tax=0.05*self.monsal
        final=self.monsal-(hra+da-tax)
        print("Total monthly salary:",final)
s=Salary("Rehman",20,"Software eng",20000)
s.disp()
s.calc()
'''


#Program 2
'''
class Student:
    def __init__(self, marks1, marks2, marks3):
        self.marks1 = marks1
        self.marks2 = marks2
        self.marks3 = marks3
        self.percentage=0
    def calc(self):
        total = self.marks1 + self.marks2 + self.marks3
        self.percentage= total / 3
        print("Total marks:",total)
        print("Percentage:",self.percentage)
class Sports:
    def __init__(self):
        self.plays = input("Enter 1 if u play the sport ,otherwise enter 0:")
        if self.plays=="1":
            self.grade=input("Enter your grade in sport(A-F):")
        else:
            self.grade="None"
    def display(self):
        print("Plays sport:",self.plays)
        print("Grade:",self.grade)
class Passorfail(Student, Sports):
    def __init__(self, marks1, marks2, marks3):
        Student.__init__(self, marks1, marks2, marks3)
        Sports.__init__(self)
    def result(self):
        self.calc()
        self.display()
        if self.percentage >= 40 and self.grade in ["A","B","c"]:
            print("Pass")
        else:
            print("Fail")
m1 = int(input("Enter marks1: "))
m2 = int(input("Enter marks2: "))
m3 = int(input("Enter marks3: "))
obj = Passorfail(m1, m2, m3)
obj.result()
'''


#Program 3
'''
class I:
    m = {
        1: ['Chips', 20, 50],
        2: ['Biscuits', 10, 30],
        3: ['Juice', 25, 20]
    }
    def show(self):
        for k, v in self.m.items():
            print(k, v[0], "| P:", v[1], "| S:", v[2])
class C(I):
    def __init__(self, n):
        self.n = n
        self.c = {}
        self.t = 0
    def add(self, p, q):
        if p in self.m and q <= self.m[p][2]:
            nm = self.m[p][0]
            pr = self.m[p][1]
            cs = pr * q
            self.c[nm] = [q, cs]
            self.t += cs
            self.m[p][2] -= q
        else:
            print("Invalid")
class B(C):
    def bill(self):
        print("\nBill for", self.n)
        for i, d in self.c.items():
            print(i, "| Q:", d[0], "| C:", d[1])
        print("Total:", self.t)
n = input("Name: ")
o = B(n)
o.show()
while True:
    p = int(input("Pid (0 exit): "))
    if p == 0:
        break
    q = int(input("Qty: "))
    o.add(p, q)
o.bill()
'''

