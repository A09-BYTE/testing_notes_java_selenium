#convert capital to small and vice versa.
#A-Z[65-90]
#a-z[97-122]
#A=65+32=97=a
#a=97-32=65=A
ch=input("Enter any Alphabet :")
ch=ord(ch)
if(ch>=65 and ch<=90):
    ch=ch-32
else:
    ch=ch-32
print(chr(ch))    
