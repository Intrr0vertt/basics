'''
class pers:
    def __init__(self,name,age):
        self._name=name
        self.age=age
    def disp(self):
        print("name:",self._name)
        print("age:",self.age)
ob=pers("amit",36)
ob.disp()
class pat(pers):
    def __init__(self,name,age ,disease):
        super().__init__(name,age)
        self.disease=disease
    def show(self):
        super().disp()
        print("Disease",self.disease)
ob1=pat("hulk",36,"anger")
ob1.show()
'''


'''
bal=50000
class bankb:
    def __init__(self,name,account_typ):
        self.name=name
        self.account_typ=account_typ

    def dis(self):
        print("name of the user:",self.name)
        print("branch of the user:",self.account_typ)
class  use(bankb):
    def __init__(self,name,account_typ,acc_no,branch):
        o=bankb(name,account_typ,)
        o.dis()
        super().__init__(name,account_typ)
        self.acc_no=acc_no
        self.branch=branch
    def displ(self):
          super().disp()
          print("account type:",self.account_typ)
          print("account number:",self.acc_no)
obj=("TONY",583104)
obj.displ()
class bank(use):
    def log():
        nam=input("enter the name")
        if(use.__name__==nam):
            print("login succesgul")
    def cal(): 

        print("----welcome to the bank of bravosi----")
        print("enter 1.for deposite\n 2.for withdraw \n 3. for balance \n 4.for loan \n 5.exit")
        ch=int(input("ENTER THE CHOICE"))
        
        if(ch==1):
            a=int(input("ENTER THE AMOUNT TO AMOUNT TO DEPOSITE"))
            bal=bal+a
            print(bal)
            if(ch==2):
                w=int(input("enter the amount to withdraw"))
                bal=bal-w
                print(bal)
        if(ch==3):
            print("crunnet amount :",bal)
            if(ch==4):
                    #  n=input("enter the name:")
                    age=int(input("ente the age:"))
                    sal=float(input("enter the slary:"))
                    cr=int(input("enter the credit score:"))
                    lm=int(input("enter the loan amount:"))
                    


                    if(age>=21):
                        if(cr>=700):
                            if(sal>=(lm/2)):
                                    print("congrats you are eligible for loan")
                                    t=int(input("enter the tenure:"))
                                    if(cr>=750):
                                                print("intest is 8%")
                                                r=8
                                                si=(lm*t*r)/100
                                                ta=lm+si
                                                print("total loan amount is :",ta)
                                    if(cr<=700)or(cr<=749):
                                                print("intest is 10%")
                                                r=10
                                                si=(lm*t*r)/100
                                                ta=lm+si
                                                print("total loan amount is :",ta)
                                        
                    else:
                        print("not eligible for loan")
            
            if(ch==5):
                exit(0)

            else :
                print("invalid credntials")
'''

