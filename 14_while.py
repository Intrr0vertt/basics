'''i=1
while(i<6):
    print(i)
    i+=1'''


'''
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
print("Simple Calculator")
while True:
    print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division\n5.Exit")
    c=int(input("Enter your choice:"))
    match(c):
        case 1:
            print(a,"+",b,"=",a+b)
        case 2:
            print(a,"-",b,"=",a-b)
        case 3:
            print(a,"*",b,"=",a*b)
        case 4:
            print(a,"/",b,"=",a/b)
        case 5:
            break
        case _:
            print("Invalid choice")
'''

'''
i=1
c=0
password="2307"
while(i<=3)and(c==0):
    p=input("Enter password:")
    if(p==password):
        print("Login successful")
        c=1
    else:
        print("Invalid password")
        i+=1
print("thank u")

'''

'''
n=int(input("Enter a number:"))
r=0
while(n!=0):
    a=n%10
    r=r*10+a
    n//=10
print(r)

'''

'''
print("Palindrome")
n=int(input("Enter a number:"))
r=0
temp=n
while(n!=0):
    a=n%10
    r=r*10+a
    n//=10
if(temp==r):
    print("Palindrome")
else:
    print("Not palindrome")
'''
  
'''
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
while True:
    if(a>=b)and(a>=c):
        print(a,"is greatest")
        break
    elif(b>=a)and(b>=c):
        print(b,"is greatest")
        break
    else:
        print(c,"is greatest")
        break
'''

  