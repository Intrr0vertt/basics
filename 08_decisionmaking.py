# #if-statement

# a=int(input("Enter a number:"))
# if(a%2==0):
#     print("Even")


#...Program1...
'''
a=input("Enter the gender(M/F):")
b=int(input("Enter age:"))
if(a=="M"):
    if(b>=21):
        print("Adult")
    else:
        print("Immature")
if(a=="F"):
    if(b>=18):
        print("Adult")
    else:
        print("Immature")
        
'''

#...Program2...

'''
a=int(input("Enter the unit consumed:"))
if((a>=0)and(a<=100)):
    bill=a*2
    print("Amount:",bill)
if((a>100)and(a<=250)):
    bill=100*2+(a-100)*3.5
    print("Amount:",bill)
if((a>250)and(a<=350)):
    bill=100*2+150*3.5+(a-250)*4.5
    print("Amount:",bill)
if(a>350):
    bill=100*2+150*3.5+100*4.5+(a-350)*5.5
    print("Amount:",bill)

'''
#...Program3...

'''

a1=input("Enter user name:")
b1=int(input(f"Enter password {a1}:"))
if(a1=="ABC")and(b1==123):
    print("You have access")
else:
    print("Invalid password")
a2=input("Enter user name:")
b2=int(input(f"Enter password {a2}:"))
if(a2=="DEF")and(b2==456):
    print("You have access")
else:
    print("Invalid password")
a3=input("Enter user name:")
b3=int(input(f"Enter password {a3}:"))
if(a3=="GHI")and(b3==789):
    print("You have access")
else:
    print("Invalid password")

'''


#...Program4...

'''

a=int(input("Enter number:"))
if(a%10==2)or(a%10==4)or(a%10==6)or(a%10==8):
    print("Last digit is",a%10)
else:
    print("Last digit is",a%10)


'''

#...Program5...

'''
a=int(input("Enter your number:"))
if(a%3==0):
    print("Its a fizz number")
    if(a%5==0):
        print("Its a buzz number")
    if(a%2==0)and(a%5==0):
        print("Its a fizz-buzz number")
else:
    print("Its a normal number")

'''

#...Program6...

# a=int(input("Enter a number:"))
# b=int(input("Enter a number:"))
# c=int(input("Enter a number:"))
# if(a>b)and(a>c):
#     print("a is greatest")
# if(b>a)and(b>c):
#     print("b is greatest")
# if(c>a)and(c>b):
#     print("c is greatest")


