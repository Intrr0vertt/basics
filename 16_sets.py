'''
s={1,2,3,4,3,5}
print(s)
p=set()
print(p)
r=set([2,4,6,8,10])
print(r)
'''

'''
l1=[2,3,4,5]
v=set(l1)
print(v)
d=set(map(int,input("Enter the elements:").split()))
print(d)
d.add(66)
print(d)
d.update([3,4])
print(d)
d.add(0)
print(d)
e=[34,12,56,1]
f=set(e)
print(f)
'''

'''
s=set()
n=int(input("Enter the number of elements in set:"))
for i in range(0,n):
    element=int(input("Enter the element:"))
    s.add(element)
print(s)
'''

'''
s={1,2,3,4,5}
sum=0
for item in s:
    print(item)
    sum=sum+item
print(sum)
'''

'''
s={1,2,3,4,5,11}
p={1,2,6,7,8,9,10}
print(s-p)
'''


'''
s1=set(map(int,input("enter the ele:").split()))
s2=set(map(int,input("enter the ele of second set:").split()))
so=set(s1)
ss=set(s2)
print(so-ss)
'''


'''
l1=[]
n=int(input("Enter the number of elements in list:"))
for i in range(0,n):    
    element=input("Enter the element:")
    l1.append(element)
s=set(l1)
print(s)
'''



lold=[]
lnew=[]
ele1=input("ente the old user email's").split()
ele2=input("enter the new email's").split()

if(lold-lnew==0):
    print("congrats your email is created")
else:
    print("try using anither name for email:")
    print("beause duplicate email found",lold-lnew)
    