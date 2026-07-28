# Sum all the items of the list

a = [1,2,3,8,5,6]
print(sum(a))

# Multiply all the items in a list
import math
a = [1,2,3,8,5,6]
print(math.prod(a))

# Get Largest Number in List
import math
a = [1,2,3,8,5,6]
print(max(a))

#Remove duplicates from a list
a = [1,1,1,3,3,3,4,4,2,2,2,5,6,6]
list1=[]
for i in a:
    if i not in list1:
        list1.append(i)
print(list1)

#Write a program to find the common elements in two lists.
L1 =[1,2,3,6,7,8]
L2 =[2,4,3,6,5,1]
common= (list(set(L1) & set(L2)))
print("The common elements in the two lists are:", common)

# largest no. by func  
def large_number(n):
    return max(n)
M = large_number(list(map(int,input("Enter list of no.:").split())))
print("Largest number:", M)

#Write a program to sort a list of numbers.
c = list(map(int,input("Enter list of no.:").split()))
d = sorted(c)
print("list in sorted order:",d)

#How do you find the length of a list without using the len() function?
def lst_len(s):
    count = 0
    for i in s:
        count += 1
    return count
p = input("Enter list of no.:").split()
print("Length of list:", lst_len(p))

# Print positive and negetive element of an list.
l =[-45,64,-12,34,-44,65]
print("All positive numbers of the list")
for i in l :
    if i >= 0:
        print(i)
print("All negetive numbers of the list")
for i in l :
    if i < 0:
        print(i)

# Mean of list element .
n = [2,24,35,65,44,29]
sum = 0
for i in n :
    sum = sum + i
print(sum/len(n))   

# find the greatest number of the list and  index too 
l = [12,38,16,19,128,96]  
largest_num = l[0]
index = 0
for i in range (len(l)):
    if l[i] > largest_num : 
         largest_num = l[i]
         index= [i]
print(f"your largest no. is {largest_num}  and its index is  {index}")

# find the 2nd largest number of the list 
l = [12,38,16,19,128,96]  
largest_num = l[0]
second_large = l[0]
for i in range (len(l)):
    if l[i] > largest_num :
         second_large = largest_num  
         largest_num = l[i]
    elif l[i] > second_large:
         second_large = l[i]      
print(f"your largest no. is {largest_num}  and 2nd largest is  {second_large}")

# check if list is sorted or not
l = [2,3,5,4,6,8,7,1]
# n= l.sort()
# if l == n :
#     print("list is sorted")
# else:
#     print("list is unsorted")    
for i in range(len(l)-1) :
    if l[i] < l[i+1]:
         continue
    else:
         print("Not sorted")    
         break
else:
     print("sorted")