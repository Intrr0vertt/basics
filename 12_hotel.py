print("Restaurant Management System ")
total=0
print("MENU\n")
print("1.Burger-120rs\n2.Biryani-180rs\n3.Sandwich-150rs\n4.Roll-100rs\n")
item1=int(input("Enter choice(1-4):"))
qty1=int(input("Enter the quantity:"))
match(item1):
    case 1:
        total=120*qty1
    case 2:
        total=180*qty1
    case 3:
        total=150*qty1
    case 4:
        total=100*qty1
item2=int(input("Enter choice(1-4):"))
qty2=int(input("Enter the quantity:"))
match(item2):
    case 1:
        total+=120*qty2
    case 2:
        total+=180*qty2
    case 3:
        total+=150*qty2
    case 4:
        total+=100*qty2
# print("DINING TYPE\n")
print("1.Dine-in\n2.Takeaway\n3.Delivery\n")
din=int(input("Enter your choice(1-3):"))
delcharge=0
match(din):
    case 1:
        print("Dine-in Selected")
    case 2:
        print("Takeaway Selected")
    case 3:
        print("Delivery Selected")
        delcharge=40

total=total+delcharge
discount=0
if(total>=1000):
    discount=total*0.20
elif(total>500):
    discount=total*0.10
else:
    discount=0
finalbill=total-discount

print("Total Amount:",total)
print("Discount:",discount)
print("Delivery Charge:",delcharge)
print("Final Amount to Pay:",finalbill)