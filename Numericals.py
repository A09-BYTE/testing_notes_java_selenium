
# find factorial of a given number  
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n*factorial(n-1)
fact=factorial(int(input("Enter a number to find its factorial: ")))
print(fact)


#Write a program to find the Fibonacci series up to n.
def fib(n):
    if n == 0 or n == 1:
        return n
    return fib(n-1)+fib(n-2)
print(fib(int(input("Enter a number to find its Fibonacci: "))))

