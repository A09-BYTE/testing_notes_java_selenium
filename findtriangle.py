# Enter any 3 sides of triangle at run time & find out this triangle is Equilateral or Scalene or Isoselese? using only if statement?
a=int(input("side1 of triangle="))
b=int(input("side2 of triangle="))
c=int(input("side3 of triangle="))
if(a==b and b==c and c==a):
    print("Triangle is equilateral")
if(a!=b and b!=c and c!=a):
    print("Triangle is scalene")
if(a==b or b==c or c==a or a!=b or b!=c  or c!=a):
    print("Trianle is Isoselese")
     
           
