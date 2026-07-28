# Separate each digit of a number and print it on the new line.
a = int(input("Enter a number to print each digit separately :"))
while a>0:
    print(a%10)
    a= a // 10

# Accept a number and print it's reverse.
a = int(input("Enter a number to print reverse  :"))
rev = 0
while a>0:
    rev = rev *10 + a % 10
    a= a // 10
print(rev)    

# Accept a number and check if it is a palindromic no. or not
a = int(input("Enter a number to print Palindrome :"))
copy = a
rev = 0
while a>0:
    rev = rev *10 + a % 10
    a= a // 10
if rev == copy :
       print("The entered number is palindrome")
else:
     print("Entered number is not a palindrome")   


# Random guessing game using a while True loop.
import random
num = random.randint(1,11)
tries = 0
while True :
     guess = int(input(" Guess a number of your choice b/t 1 to 10 : "))  
     if guess == num :
         tries+= 1
         print(f"You are right after {tries} trial .. congratulations:)  ")
         break  
     elif num < guess :
          print("Go a little lower")
          tries += 1
     elif num > guess:
          print("go a little higher")
          tries += 1     
     else:
         tries+= 1
         print(" Oops! you're wrong ")      
