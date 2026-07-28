# Enter any temp. at run time & if temp. in Celcius then converts into Fahrenheit & vice...versa? using only if...else  statement?
from astropy import unit as cel
T=int(input("Enter temp. T= ",cel))

if(T is  cel):
    cel=(T-32)*5%9
    print("temp in celcius =",cel)
          
    
    
