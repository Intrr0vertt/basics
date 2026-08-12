# str="string"
# s='play'
# s2=str+" "+s
# print(s2)
# print(s2[5])
# print((str+" ")*3)
# print(str[2:4])
# print(str[-5:-1])
# print('t' in str)
# print(len(str))


# a=input("Enter string:")
# print(len(a))
# a1=a.lower()
# print(a1)
# print('a' in a1)
# print('e' in a1)
# print('i' in a1)
# print('o' in a1)
# print('u' in a1)


#swap first and last char
# a=input("Enter string:")
# b=len(a)
# s=a[b-1]+a[1:b-1]+a[0]
# print(s)


a=input("Enter string:")
f=input("Enter String:")
b=len(a)
s=a[0]
c=int(b/2)
d=a[:c]+f+a[c:]
print(d)
s1=a[1:b-1]
s2=a[b-1]
print(s+s1+s2)
# print(s)
# print(s1)
# print(s2)
# print(a) 





#password generation

# a=input("Enter your name:")
# b=input("Enter your birth year:")
# print("Password is:",a[0:4]+b)