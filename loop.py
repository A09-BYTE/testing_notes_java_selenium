# Accept an integer and print Hello World n times.
n = int(input("Enter a number to print hello world:"))
for i in range(n):
    print("Hello World")


# print natural number till n 
n= int(input("Enter a number to print natural numbers:"))
for i in range(1,n+1):
    print(i)

# print number in reverse order till n
n= int(input("Enter a number to print reverse counting:"))
for i in range(n,0,-1):
    print(i)

# Take input and print table.
m = int(input("Enter a number to print its table:"))
for i in range(m, (m*10)+1, m):
    print(i)

''' m = int(input("Enter a number to print its table:"))
for i in range(1,11):
    print(f"{m} x {i} = {m*i}") '''

# accept a number and print the sum of numbers till n 

v = int(input("Enter a number to print the sum of numbers till n:"))
total =0 
for i in range(1,v+1):
    total+=i
print(f"The sum of numbers till {v} is: {total}")

# accept a number and print the factorial of that number
f = int(input("Enter a number to print the factorial of:"))
fact = 1
for i in range(1,f+1):
    fact*=i
print(f"The factorial of {f} is: {fact}")


# print the sum of even and odd numbers in a range separately
n = int(input("Enter a number of your choice :"))
even_sum =0
odd_sum =0
for i in range(1,n+1):
    if i%2 == 0:
        even_sum += i
    else:
        odd_sum += i

print(f"The sum of even and odd numbers till {n} respectively are: {even_sum} , {odd_sum}")

# print factors of a number
n = int(input("enter a number to find its factors: "))
for i in range (1, n+1):
    if n % i == 0:
        print(f"{i} is factor of {n}")

# find given number is  perfect no. or not .
n = int(input("enter a number to find it is perfect no. or not:"))
sum = 0
for i in range(1,n):
    if n % i ==0 :
        sum+=i
if sum == n :
    print(f"{n} is a perfect number")
else:
    print(f"{n} is not a perfect number")

# find given number is prime no. or not .
n = int(input("enter a number to find no. is prime or not:"))
count =0 
for i in range (1,n+1):
    if n % i == 0:
        count+=1
if count == 2:
    print(f"{n} is a prime no.")
else:
    print(f"{n} is not a prime no.")

# Reverse a string using for loop 
a = "Anshika"
b=" "
for i in range (len(a)-1,-1,-1):
    b= b + a[i]
print (b)

#check if no. is palindrome or not
a = input("enter a string: ")
b = ""
for i in range (len(a)-1,-1,-1):
    b = b + a[i]
    
if b == a: 
    print(f"{a} is palindrome")
else:
    print(f"{a} is not palindrome")      