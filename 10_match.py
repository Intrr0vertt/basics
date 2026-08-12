'''

ch=int(input("Enter the number between 1 to 10:"))
match(ch):
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case 4:
        print("Four")
    case 5:
        print("Five")
    case 6:
        print("Six")
    case 7:
        print("Seven")
    case 8:
        print("Eight")
    case 9:
        print("Nine")
    case 10:
        print("Ten")

'''




len=int(input("Enter length:"))
br=int(input("Enter breadth:"))
hei=int(input("Enter height:"))
side=int(input("Enter the side:"))
r=int(input("Enter the radius:"))
print("1.Square\n2.Triangle\n3.Rectangle\n4.Circle\n")
ch=int(input("Enter choice(1-4):"))
match(ch):
    case 1:
        print("1.Area\n2.Perimeter\n")
        a=int(input("Enter choice(1/2):"))
        if(a==1):
            area=side*side
            print("Area of square:",area)
        elif(a==2):
            perimeter=4*side
            print("Perimeter of square:",perimeter)
        else:
            print("Invalid")
    case 2:
        print("1.Area\n2.Perimeter\n")
        a=int(input("Enter choice(1/2):"))
        if(a==1):
            area=0.5*br*hei
            print("Area of triangle:",area)
        elif(a==2):
            perimeter=br*br*br
            print("Perimeter of triangle:",perimeter)
        else:
            print("Invalid")
    case 3:
        print("1.Area\n2.Perimeter\n")
        a=int(input("Enter choice(1/2):"))
        if(a==1):
            area=len*br
            print("Area of rectangle:",area)
        elif(a==2):
            perimeter=2*(len+hei)
            print("Perimeter of rectangle:",perimeter)
        else:
            print("Invalid")
    case 4:
        print("1.Area\n2.Perimeter\n")
        a=int(input("Enter choice(1/2):"))
        if(a==1):
            area=3.14*r*r
            print("Area of circle:",area)
        elif(a==2):
            perimeter=2*3.14*r
            print("Perimeter of circle:",perimeter)
        else:
            print("Invalid")
    