# How to merge two dictionaries in Python?
dict1 = {'Name':'John', 'Age': 25,'City': 'abx'}
dict2 = {'City': 'New York', 'Country': 'USA'}
dict2.update(dict1)
print("updated Dictionary:", dict2)

# Write a Python script to merge two Python dictionaries 
d1 ={10:100,20:200,30:300}
d2 ={40:400,50:500,60:600}


for i in d2 :
    d1[i] = d2[i]
print(f"merge two dict {d1}")    

# Write a Python program to sum all the values in a dictionary.
d1 ={10:100,20:200,30:300}
sum = 0
for i in d1 :
    sum = sum + d1[i]
print(f"total sum is {sum}") 

#Count the frequency of each element in a list.
a = [1,1,1,1,2,2,2,2,2,2,3,3,3,3,3,4,4,5,6,7,8]
dict = {}
for i in a :
    if i in dict.keys() :
        dict[i] += 1 
    else :
        dict[i] = 1
print(f"So the frequency of each element is {dict}")   

#Write a Python program to combine two dictionary by adding values for common keys.
d1 ={10:100,20:200,40:300}
d2 ={40:400,50:500,60:600}

for i in d2 :
    if i in d1.keys():
     d1[i] += d2[i]
    else:
       d1[i] = d2[i]
print(f"adding value for common keys{d1}")