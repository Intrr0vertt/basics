'''item=["Rehman",200,"Charan",100]
print(item)
print(item[0])'''
'''
num=[1,2,3,4,5,6,7,8,9,10]
print(len(num))

print(num)
for i in range(0,len(num)-1):
    print(num[i])

'''


'''num=[]
n=int(input("Enter the size of the elements:"))
for i in range(0,n):
    a=input("Enter the element:")
    num.append(a)
print(num)
'''


'''s,a=0,0
l1=[]
n=int(input("Enter the number of elements in list:"))
for i in range(0,n):
    element=input("Enter the element:")
    s=s+int(element)
    l1.append(element)
a=s/n
print(l1)
print(s)
print(a)
'''


'''l1=[]
l2=[]
n=int(input("Enter the number of elements in list:"))
for i in range(0,n):
    element=input("Enter the element:")
    l1.append(element)
    l2.append(int(element)**2)
print(l1)
print(l2)'''


'''
l1=[]
n=input("Enter a word:")
for i in n:
    l1.append(i)
print(l1)
'''


'''
l1=[]
l2=[]
n=input("Enter a word:")
n=n.lower()
for i in n:
    if i in 'aeiou':
        l1.append(i)
    else:
        l2.append(i)
print(l1)
print(l2)

'''


'''
l1=[]
print("1.Start\n2.Append\n3.Pop\n4.Exit\n")
ch=int(input("Enter your choice:"))
while(ch!=4):
    match(ch):
        case 1:
            element=input("Enter the element to insert:")
            l1.insert(0,element)
            print(l1)
        case 2:
            element=input("Enter the element to append:")
            l1.append(element)
            print(l1)
        case 3:
            if(len(l1)==0):
                print("list is empty")
            else:
                l1.pop()
                print(l1)
        case 4:
            break
        case _:
            print("Invalid choice")
    ch=int(input("Enter ur choice:"))
'''



'''
l1=[]
l2=[]
print("1.Student\n2.Marks\n3.Pop\n4.Insert at specific pos for student(1)and marks(2)\n5.Exit\n")
ch=int(input("Enter your choice:"))
while(ch!=5):
    match(ch):
        case 1:
            element=input("Enter the student name:")
            l1.append(element)
            print(l1)
        case 2:
            element=float(input("Enter the marks:"))
            l2.append(element)
            print(l2)
        case 3:
            if(len(l1)==0)or(len(l2)==0):
                print("list is empty")
            else:
                l1.pop()
                l2.pop()
                print(l1)
                print(l2)
        case 4:
            print("1.Student\n2.Marks")
            c=int(input("Enter your choice:"))
            match(c):
                case 1:
                    element=input("Enter the student name:")
                    pos=int(input("Enter the position:"))
                    l1.insert(pos,element)
                    print(l1)
                case 2:
                    element=float(input("Enter the marks:"))
                    pos=int(input("Enter the position:"))
                    l2.insert(pos,element)
                    print(l2)
        case 5:
            break
        case _:
            print("Invalid choice")
    ch=int(input("Enter ur choice:"))

'''


'''l1=[1,2,3]
l2=[x*x for x in l1]
print(l2)'''


'''
print("Even in one list and odd in another list")
l1=[]
l2=[]
n=int(input("Enter the number of elements in list:"))
for i in range(0,n):
    element=int(input("Enter the element:"))
    if(element%2==0):
        l1.append(element)
    else:
        l2.append(element)  
print("Even numbers:",l1)
print("Odd numbers:",l2) 
'''

'''
l1=[1,2,3]
l2=[x for x in l1 if x%2==0]
l3=[x for x in l1 if x not in l2]
print(l2)
print(l3)
'''

# l1=[2,4,5,76,78]
# print(l1[2:4])


'''
l=[["Rehman","Charan","Vinay"],[200,100,55]]
print(l[0])
print(l[1])
print(l[0][1])
print(l[1][2]) 
'''


'''
r=int(input("Enter the number of rows:"))
c=int(input("Enter the number of columns:"))
nestedlist=[]
for i in range(r):
    row=[]
    for j in range(c):
        element=input("Enter the element:")
        row.append(element)
    nestedlist.append(row)
print(nestedlist)
'''


'''
r=int(input("Enter the number of records:"))
students=[]
for i in range(r):
    row=[]
    name=input("Enter the student name:")
    row.append(name)
    marks=int(input("Enter the marks:"))
    row.append(marks)
    students.append(row)
print(students)
hname=students[0][0]
h=students[0][1]
for item in students:
    if(h<item[1]):
        h=item[1]
        hname=item[0]
print(hname,"scored:",h)
'''


'''
print("1.Pizza\n2.Burger\n3.Pasta\n4.Exit")
menu=[["Pizza",200],["Burger",100],["Pasta",150]]
bill=0
while True:
    choice=int(input("Enter your choice:"))
    match(choice):
        case 1:
            bill+=menu[0][1]
            print("You ordered:",menu[0][0])
            print("Your bill is:",bill)
        case 2:
            bill+=menu[1][1]
            print("You ordered:",menu[1][0])
            print("Your bill is:",bill)
        case 3:
            bill+=menu[2][1]
            print("You ordered:",menu[2][0])
            print("Your bill is:",bill)
        case 4:
            print("Thank you for visiting")
            break
        case _:
            print("Invalid choice")
'''


'''
print("Menu driven program for banking management system using lists")
l1=[]
l2=[]
bal=0
print("1.Create account\n2.Deposit\n3.Withdraw\n4.Display\n5.Exit")
while True:
    choice=int(input("Enter your choice:"))
    match(choice):
        case 1:
            name=input("Enter the account holder name:")
            l1.append(name)
            pin=input("Enter the pin:")
            l2.append(pin)
            print("Account created successfully")
        case 2:
            name=input("Enter the account holder name:")
            if name in l1:
                index=l1.index(name)
                pin=input("Enter the pin:")
                if pin==l2[index]:
                    amount=float(input("Enter the amount to deposit:"))
                    bal+=amount
                    print("Amount deposited successfully")
                    print("Current balance:",bal)
                else:
                    print("Invalid pin")
            else:
                print("Account not found")
        case 3:
            name=input("Enter the account holder name:")
            if name in l1:
                index=l1.index(name)
                pin=input("Enter the pin:")
                if pin==l2[index]:
                    amount=float(input("Enter the amount to withdraw:"))
                    if amount<=bal:
                        bal-=amount
                        print("Amount withdrawn successfully")
                        print("Current balance:",bal)
                    else:
                        print("Insufficient balance")
                else:
                    print("Invalid pin")
            else:
                print("Account not found")
        case 4:
            name=input("Enter the account holder name:")
            if name in l1:
                index=l1.index(name)
                pin=input("Enter the pin:")
                if pin==l2[index]:
                    print("Account holder name:",name)
                    print("Current balance:",bal)
                else:
                    print("Invalid pin")
            else:
                print("Account not found")
        case 5:
            print("Thank you for visiting")
            break
        case _:
            print("Invalid choice")
'''