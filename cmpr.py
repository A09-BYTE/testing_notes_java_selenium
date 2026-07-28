a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a == b :
    print("Both numbers are equal")
elif a >b :
    print("First number is greater than second number")
elif a < b:
    print("First number is less than second number")


# Accept the gender from the user as char and print the respective greeting message. 

G = input("Enter the Gender (Male/ Female): " )
if G == "Male" or G == "male":
    print("Good Morning Sir")
elif G == "Female" or G == "female":
    print("Good morning Ma'am") 


# Check whether the number is even or odd.
n = int(input("Enter a number: "))
if n % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

# take input (name and age ) and check the eligibility for voting.
name = input("Enter your name:")
age = int(input("Enter your age:"))
if age >=18 :
    print(f"Hello {name}, you are eligible for voting.")
else:
    print (f"Hello {name} , you are not eligible for voting. ")

# accept a year and check whether it is leap year or not
y = int(input("Enter the year:"))
if(y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):
    print(f"{y} is  a leap year.")
else:
    print(f"{y} is not a leap year.")

"""
take the input of temperature in celsius.

Below 0°C- "Freezing Cold"

0°C to 10°C- "Very Cold

10°C to 20°C - "Cold"

20°C to 30°C - "Pleasant

30°C to 40°C - "Hot"

Above 40°C- "Very Hot """

Temp = int(input("Enter the temperature in Celsius: "))
if Temp < 0 :
    print("Freezing Cold")
elif Temp >= 0 and Temp <= 10 :
    print("Very Cold")
elif Temp > 10 and Temp <= 20 :
    print("Cold")
elif Temp > 20 and Temp <=30 :
    print("Pleasant")
elif Temp > 30 and Temp <=40 :
     print("Hot")
elif Temp > 40 :
    print("Very Hot")