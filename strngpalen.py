#Check the string is palindrome or not
s = input("Enter a string: ")
if s == s[::-1] or s == s.lower()[::-1] or s == s.upper()[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")   


#Count the number of vowels in a string
b =input("Enter a string: ")
count = 0
for i in b:
    if i in "aeiouAEIOU":
        count += 1
print("The number of vowels in the string is:", count)

# Reverse a string using function
def st(s):
    return s[::-1]
S1 = st(input("Enter a string: "))
print(S1)

# How can you count the occurrences of each character in a string?
from collections import Counter
s = input("Enter a string:")
print(Counter(s))


# How do you convert a list of strings to uppercase?
def convert_uppercase(lst):
    return [item.upper() for item in lst]
strings = input("Enter strings separated by space: ").split()
print("Uppercase List:", convert_uppercase(strings))


