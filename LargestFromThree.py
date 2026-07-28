a=int(input("Enter the value of a :"))
b=int(input("Enter the value of b :"))
c=int(input("Enter the value of c :"))

large=a
if(b>large):
    large=b
if(c>large):
    large=c
print("Largest no.=",large)
