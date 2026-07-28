# Write a program to find the intersection of two sets.
def intersection(s1,s2):
    return set(s1) & set(s2)
print(intersection(input("Enter first set of elements: ").split(), input("Enter second set of elements: ").split()))


s = {1,2,7,8,3,4,5,6}
for i in s :
    print(i)

a = {1,2,3,4,5}
b = {4,5,6,7,8}
s = a|b  # a.union(b)
print(s)
t = a&b #a.intersection(b) 
print(t)
u = a-b # a.difference(b)
v = b-a # b.difference(a)
w = a^b #a.symmetric_difference(b)
print(u)
print(v)
print(w)