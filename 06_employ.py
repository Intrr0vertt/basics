a=input("Enter employee name:")
sal=float(input("Enter monthly salary:"))
hra=0.2*sal
da=0.1*sal
tax=0.05*sal
income=sal-hra-da-tax
print(income)
print(hra)
print(da)
print(tax)