sn="Rehman"
sp=123
an="Harsh"
ap=345
stud=input("Enter student name:")
spass=int(input("Enter student password:"))
admin=input("Enter the admin name:")
apass=int(input("Enter the admin password:"))
print("1.Student\n2.Admin")
ch=int(input("Enter choice:"))
match(ch):
    case 1:
        if(sn==stud)and(sp==spass):
            print("Correct credential")
            roll=int(input("Enter roll number:"))
            dept=input("Enter dept:")
            yr=int(input("Enter the year of joining"))
            m1=float(input("Enter the marks:"))  
            m2=float(input("Enter the marks:")) 
            m3=float(input("Enter the marks:")) 
            fee=float(input("Enter the fee:"))
            print("1.Display\n2.Calculation\n3.Scholarship\n")
            a=int(input("Enter the choice(1/2/3)"))
            match(a):
                case 1:
                    print(stud)
                    print(roll)
                    print(dept)
                    print(yr)
                    print(fee)
                case 2:
                    if((m1+m2+m3)/3 >= 95):
                        print("A+")
                    elif((m1+m2+m3)/3 >= 90 or (m1+m2+m3)/3 < 95):
                        print("A")
                    else:
                        print("B+")
                case 3:
                    grade=input("Enter grade achieved:")
                    if(grade=="A+"):
                        print(fee/0.5)
                    elif(grade=="A"):
                        print(fee/0.4)
                    elif(grade=="B+"):
                        print(fee/0.3)
                    else:
                        print("Invalid")
        else:
            print("Incorrect")
    case 2:
        if(an==admin)and(ap==apass):
            print("Correct credential")
            dept=input("Enter dept:")
            post=input("Enter the post:")
            sal=float(input("Enter salary:"))
            print("1.Display\n2.Deduction\n")
            a=int(input("Enter choice(1/2):"))
            match(a):
                case 1:
                    print(admin)
                    print(dept)
                    print(post)
                    print(sal)
                case 2:
                    hra=sal*0.2
                    da=sal*0.1
                    tax=sal*0.05
                    gs=sal-hra-da-tax
                    print("Salary:",gs)
        else:
            print("Invalid")