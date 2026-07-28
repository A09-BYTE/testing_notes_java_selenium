# Check whether the number is Prime number
a = int(input("Enter a number"))
count=0
if (a == 1 or a <= 0 ):
    print(" number is not prime")
if (a > 1):
    for i in range(1,a+1):
        if(a%i)==0:
          count=count+1
    if count==2:
        print("Number is Prime")
    else:
        print("Number is not prime")