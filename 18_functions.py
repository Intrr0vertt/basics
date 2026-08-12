'''def mul():
    a=4
    b=8
    print(a*b)
def add():
    a=4
    b=8
    print(a+b)
def sub():
    a=4
    b=8
    print(a-b)
def div():
    a=4
    b=8
    print(a/b)
add()
sub()
mul()
div()'''


'''
def add():
    a=4
    b=8
    print(a+b)
def sub(c,d):
    print(c-d)
def mul(c,d):
    print(c*d)
def div(c,d):
    print(c/d)
add()
sub(4,8)
mul(4,8)
div(4,8)
'''

'''
def mul():
    e=5
    f=9
    return e*f
def div(g,h):
    return g/h
print(mul())
print(div(5,9))
'''


'''
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Exit")
ch=int(input("Enter your choice:"))
a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
while ch!=5:
    if ch==1:
        print("Addition:",add(a,b))
    elif ch==2:
        print("Subtraction:",sub(a,b))
    elif ch==3:
        print("Multiplication:",mul(a,b))
    elif ch==4:
        print("Division:",div(a,b))
    else:
        print("Invalid choice")
    ch=int(input("Enter your choice:"))
'''


#Menu driven program using functions for shapes
'''
def area_circle(r):
    return 3.14*r*r
def area_rectangle(l,b):
    return l*b
def area_square(s):
    return s*s
def area_triangle(b,h):
    return 0.5*b*h
def circum_circle(r):
    return 2*3.14*r
def peri_rectangle(l,b):
    return 2*(l+b)
def peri_square(s):
    return 4*s
def peri_triangle(a,b,c):
    return a+b+c
print("1.Circle\n2.Rectangle\n3.Square\n4.Triangle\n5.Exit")
ch=int(input("Enter your choice:"))
while ch!=5:
    match ch:
        case 1:
            print("1.Area\n2.Circumference")
            ch1=int(input("Enter your choice:"))
            if ch1==1:
                r=float(input("Enter the radius:"))
                print("Area of circle:",area_circle(r))
            elif ch1==2:
                r=float(input("Enter the radius:"))
                print("Circumference of circle:",circum_circle(r))

        case 2:
            print("1.Area\n2.Perimeter")
            ch2=int(input("Enter your choice:"))
            if ch2==1:
                l=float(input("Enter the length:"))
                b=float(input("Enter the breadth:"))
                print("Area of rectangle:",area_rectangle(l,b))
            elif ch2==2:
                l=float(input("Enter the length:"))
                b=float(input("Enter the breadth:"))
                print("Perimeter of rectangle:",peri_rectangle(l,b))
        case 3:
            print("1.Area\n2.Perimeter")
            ch3=int(input("Enter your choice:"))
            if ch3==1:
                s=float(input("Enter the side:"))
                print("Area of square:",area_square(s))
            elif ch3==2:
                s=float(input("Enter the side:"))
                print("Perimeter of square:",peri_square(s))
        case 4:
            print("1.Area\n2.Perimeter")
            ch4=int(input("Enter your choice:"))
            if ch4==1:
                b=float(input("Enter the base:"))
                h=float(input("Enter the height:"))
                print("Area of triangle:",area_triangle(b,h))
            elif ch4==2:
                a=float(input("Enter the first side:"))
                b=float(input("Enter the second side:"))
                c=float(input("Enter the third side:"))
                print("Perimeter of triangle:",peri_triangle(a,b,c))
    ch=int(input("Enter your choice:"))
'''


'''
def a_c(r):
    return 3.14*r*r
def p_c(r):
    return 6.28*r
def a_s(s):
    return s*s
def p_s(s):
    return 4*s
def a_r(l,b):
    return l*b
def p_r(l,b):
    return 2*(l+b)
while True:
    print('1.circle\n2.square\n3.rectangle\n4.exit')
    ch=int(input('enter your choice'))
    match ch:
        case 1:
            r=int(input('enter radius'))
            print('area=',a_c(r),'perimeter=',p_c(r))
        case 2:
            s=int(input('enter side'))
            print('area=',a_s(s),'perimeter=',p_s(s))
        case 3:
            l=int(input('enter length'))
            b=int(input('enter bredth'))
            print('area=',a_r(l,b),'perimeter=',p_r(l,b))
        case 4:
            break
        case _:
            print('invalid i/p')
'''

'''
def disp(num):
    for i in num:
        print(i)
num=[1,2,3,4,5]
disp(num)'''


'''
def work(name,marks):
    g=marks[0]
    n=""
    sum=0
    l=len(marks)
    for i in range(l):
      sum=sum+marks[i]
      if(g<marks[i]):
         g=marks[i]
         n=name[i]
    for sn,sm in zip(name,marks):
        print(sn," ",sm)
    print("Average=",sum/l)
    print(n,"scored highest:",g)
    return n,g
name=["a","b","c"]
marks=[45,32,89]
high,highmarks=work(name,marks)
print(high)
'''


'''
def dupl(l1):
    l2=[]
    for i in l1:
        if i not in l2:
            l2.append(i)
    return l2
l1=[1,2,3,4,5,1,2,3]
l3=dupl(l1)
print(l3) 
'''


'''
movies = ["Leo", "Jailer", "Salaar"]
shows = ["10:00 AM", "2:00 PM", "6:00 PM"]
prices = [150, 180, 200]
seats = [
    [50, 50, 50],   
    [50, 50, 50],   
    [50, 50, 50]  
]
print("Available Movies:")
for i in range(len(movies)):
    print(i + 1, ".", movies[i], "- ₹", prices[i])
movie_choice = int(input("\nSelect Movie (Enter number): ")) - 1
if movie_choice < 0 or movie_choice >= len(movies):
    print("Invalid movie choice!")
else:
    print("\nAvailable Shows for", movies[movie_choice])
    for i in range(len(shows)):
        print(i + 1, ".", shows[i], 
              "- Seats Left:", seats[movie_choice][i])
    show_choice = int(input("\nSelect Show (Enter number): ")) - 1
    if show_choice < 0 or show_choice >= len(shows):
        print("Invalid show choice!")
    else:
        available_seats = seats[movie_choice][show_choice]
        if available_seats == 0:
            print(" Sorry! Show is fully booked.")
        else:
            ticket_count = int(input("Enter number of tickets: "))
            
            if ticket_count <= available_seats:
                total_price = ticket_count * prices[movie_choice]
                
                seats[movie_choice][show_choice] -= ticket_count
                
                print("\nBooking Confirmed!")
                print("Movie:", movies[movie_choice])
                print("Show:", shows[show_choice])
                print("Tickets:", ticket_count)
                print("Total Price: ₹", total_price)
                print("Seats Remaining:", seats[movie_choice][show_choice])
            else:
                print(" Not enough seats available!")
'''

'''
movies=[]
a=0
bill=0
n=0
def add():
    name=input("Enter the movie name:")
    movies.append(name)
def seats():
    n=int(input("Enter the number of seats:"))
    print("150 for platinum\n100 for gold\n50 for silver")
    ch=int(input("Enter your choice:"))
    if(ch==1):
        a=150
    elif(ch==2):
        a=100   
    elif(ch==3):
        a=50
    else:
        a=0
def total():
    bill=bill+(a*n)
'''



movies = []
items = []
a = 0
bill = 0
prices = {1: 150, 2: 100, 3: 50}
n = 0
def add():
    name = input("Enter the movie name: ")
    movies.append(name)
    print("Movie added successfully! ")
def seats():
    global bill
    n = int(input("Enter the number of seats: "))
    print("1. Platinum - 150\n2. Gold - 100\n3. Silver - 50")
    ch = int(input("Enter your choice: "))
    if(ch==1):
        a=150
    elif(ch==2):
        a=100
    elif(ch==3):
        a=50
    else:
        a=0
    bill += a * n
def total():
    for items in movies:
        print(items)
        
    print("Total bill: ", bill)
def display_movies():
    print("Movies available: ", movies)
while True:
    print("\n1. Add movie\n2. Book seats\n3. Total bill\n4. Display movies Booked\n5. Exit")
    ch = int(input("Enter your choice: "))
    match ch:
        case 1:
            add()
        case 2:
            seats()
            print("Seats booked at price: ", bill)

        case 3:
            total()
        case 4:
            display_movies()
        case 5:
            print("Thank you!")
            break
        case _:
            print("Invalid choice")



