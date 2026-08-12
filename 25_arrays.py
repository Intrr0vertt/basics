#ARRAY
'''
num=[]
n=int(input("Enter the number of elements you want to add in the array:"))
for i in range(n):
    e=int(input("Enter the element:"))
    num.append(e)
print(num)
g=num[0]
g2=0
for i in num:
    if i>g:
        g2=g
        g=i  
print(g2)
'''


'''
num = []
n = int(input("Enter the number of elements you want to add in the array: "))
for i in range(n):
    e = int(input("Enter the element: "))
    num.append(e)
print(num)
count = num.count(0)
for i in range(count):
    num.remove(0)
for i in range(count):
    num.append(0)
print(num)
'''


'''
num=[]
n=int(input("Enter the number of elements you want to add in the array:"))
for i in range(n):
    e=int(input("Enter the element:"))
    num.append(e)
print(num)
zero=[]
number=[]
for i in num:
    if i==0:
        zero.append(i)
    else:
        number.append(i)
final=number+zero
print(final)
'''


'''
original=[]
s=int(input("Enter the element to start:"))
e=int(input("Enter the range to end:"))
for i in range(s,e+1):
    original.append(i)
print(original)
l=len(original)
new=[]
for i in range(l):
    e=int(input("Enter the element:"))
    new.append(e)
print(new)
miss=[]
for j in original:
    if j not in new:
        miss.append(j)
print(miss)
'''

'''
num=[]
n=int(input("Enter the range  of array:"))
for i in range(n):
    e=int(input("Enter the element:"))
    num.append(e)
pos=int(input("Enter the clockwise rotation digit:"))
pos=pos%n
num=num[pos:]+num[:pos]
print(num)
'''


'''
import array
a=array.array('i',[])
n=int(input("Enter the number of elements:"))
for i in range(n):
    e=int(input("Enter element:"))
    a.append(e)
print(a)
pos=int(input("Enter the position to input the number:"))
num=int(input("Enter the number to be input:"))
b=a[:pos-1]
b.append(num)
b.extend(a[pos-1:])
print(b)  
'''


'''
import array
a=array.array('i',[])
n=int(input("Enter the number of elements:"))
for i in range(n):
    e=int(input("Enter element:"))
    a.append(e)
sum=int(input("Enter the sum:"))
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==sum:
            b=array.array('i',[])
            b.append(a[i])
            b.append(a[j])
            print(b)
'''



