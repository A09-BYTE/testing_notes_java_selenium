# Enter any basic salary at run time & find out da, hra, ta & net salary?
"""if basic salary>35000 then
da=10% of basic salary
hra=20% of basic salary
ta=5% of basic salary
else:
da=5% of basic salary
hra=10% of basic salary
ta=2% of basic salary
then find out net salary? """

S=int(input("Enter the salary S = "))

if(S>35000):
    da=(10*S)/100
    hra=(20*S)/100
    ta=(5*S)/100
    netS=S-(da+hra+ta)
    print("da of the given salary = ",da)
    print("hra of the given salary = ",hra)
    print("ta of the given salary = ",ta)
    print("net salary = ",netS)
else:
    da=(5*S)/100
    hra=(10*S)/100
    ta=(2*S)/100
    netS=S-(da+hra+ta)
    print("da of the given salary = ",da)
    print("hra of the given salary = ",hra)
    print("ta of the given salary = ",ta)
    print("net salary = ",netS)
    
