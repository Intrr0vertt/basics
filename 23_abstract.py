'''
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return 3.14*self.radius**2
ob=Circle(7)
a=ob.area()
print(a)
ob.show()
'''


'''
from abc import ABC,abstractmethod
class shape(ABC):
    def __init__(self,name):
        self.name=name
    @abstractmethod
    def area(self):
        pass
    def show(self):
        print("name:",self.name)
        print("this is an abstratct class")
class circle(shape):
    def __init__(self, name,radius):
        super().__init__(name)
        self.radius=radius
    def area(self):
        return 3.142*self.radius**2
ob=circle("arun",7)
a=ob.area()
print(a)
ob.show()'''


'''
from abc import ABC,abstractmethod

class student(ABC):
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
    @abstractmethod
    def cal(self):
        pass
    def dis(self):
        print("name:",self.name)
        print("age:",self.age)
        print("gender:",self.gender)
class teacher(student):
    def __init__(self, name, age, gender,salary):
        super().__init__(name, age, gender)
        self.salary=salary
    def cal(self):
            if self.salary>50000:
                 hra=0.15*self.salary
                 da=0.1*self.salary
                 tax=0.05*self.salary
                 self.netsalary=self.salary-hra-da-tax
            else:
                 print("insufficent salary")
    def disp(self):
         super().dis()
         print("net slary :",self.salary)

name=input("enter the name")
age=int(input("enter the age"))
gender=input("gender")
salary=int(input("enter the salary"))
o=teacher(name,age,gender,salary)
o.cal()
o.disp()
'''