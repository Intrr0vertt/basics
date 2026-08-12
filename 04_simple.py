len=int(input("Enter length:"))
br=int(input("Enter breadth:"))
hei=int(input("Enter height:"))
b=int(input("Enter the base:"))
side=int(input("Enter the side:"))
area_sq=side*side
peri_sq=4*side
area_rec=len*br
peri_rec=2*(len+br)
area_tri=0.5*b*hei
peri_tri=0.25*b*hei
print("Area of square:",area_sq)
print("Perimeter of square:",peri_sq)
print("Area of rectangle:",area_rec)
print("Perimeter of rectangle:",peri_rec)
print("Area of Triangle:",area_tri)
print("Perimeter of Triangle:",peri_tri)
