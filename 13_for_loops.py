# for i in range(1,11):
#     print("5 x",i,"=",5*i)
'''
r=int(input("Enter range:"))
for i in range(1,r):
    print("5 x",i,"=",5*i)
''' 
'''
r=int(input("Enter range:"))
for i in range(1,r,2):                #range(initialization,condition,updation)
    print("5 x",i,"=",5*i)

'''
'''
n=input("Enter name:")
for i in (n):
    print(i)

'''

"""
a=int(input("Enter starting range:"))
b=int(input("Enter end range:"))
for i in range(a,b-1,-1):
    print(i)
"""

'''
a=input("Enter a number:")
# n=int(a)
pro=1
# for i in range(len(a)):
#     pro*=n%10
#     n//=10
# print(pro)
for i in a:
    pro*=int(i)    #type casting
print(pro)
'''

'''
# import math as mh
a=input("Enter a number:")
s=''
for i in a:
    # s=s+str(mh.pow(int(i),2))
    s=s+str(int(i)**2)
print(s)
'''


'''
a=int(input("Enter a number:"))

sum=0
for i in range(a+1):
    sum+=i
print(sum)
'''

'''
a=input("Enter a word:")
s=a.lower()
v=0
c=0
for i in s:
    # if(i=='a')or(i=='e')or(i=='o')or(i=='i')or(i=='u'):
    if(i in 'aeiou'):
        v+=1
    else:
        c+=1
print(v,c)
'''

'''
a=int(input("Enter a number:"))
fact=0
for i in range(a+1):
    fact+=i
print(fact)

'''

'''
a=input("Enter a sentence:")
s=a.split()
for i in s:
    print(i)
'''

# for i in range(0,5):
#     for j in range(0,i):
#         print(i," ",j)


'''a=int(input("Enter a number:"))
k=1
for i in range(2,a//2):
    if(a%i==0):
        k=0
if(k==0):
    print("no prime")
else:
    print("Prime")  '''



'''a=int(input('start:'))
b=int(input('end:'))
for i in range(a,b+1):
    k=1
    for j in range(2,i):
        if(i%j==0):
            k=0
    if(k==1):
        print(i)'''

'''
n=input("Enter the number:")
m=input("Enter the number:")
for i in n:
    for j in m:
        print(i,'x',j,'=',int(i)*int(j))
'''

'''
a=input("Enter string:")
b=input("Enter string:")
v='aeiou'
for i in a:
    for j in b:
        if(i in v) and (j not in v):
            print(i,'-',j)            
'''

'''
a=input("Enter a number")
l=len(a.strip())
num=0
for i in a:
    num+=int(i)**l
if(num==int(a)):
    print("Armstrong")
else:
    print("not an arms")
'''

'''
a=input("Enter a word:")
s=""
for i in a:
    if i in s:
        continue
    else:
        s+=i
print(s)
'''


