# a=10
# b=20
# a,b=b,a
# print(a,b)

#Swapping
# a=10
# b=20
# c=30
# a,b,c=b,c,a
# print(a,b,c)
'''
a=int(input("Enter a number:"))
b=int(input("Enter a number:"))

a=a+b
b=a-b
a=a-b
print(a,b)
'''

a=10
b=20
c=30
a=a+b+c
b=a-(b+c)
c=b-(a+c)
a=c-(a+b)
print(a,b,c)