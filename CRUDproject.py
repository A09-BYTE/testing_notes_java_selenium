from pathlib import Path
import os 
def readfileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i , items in enumerate(items):
        print(f"{i+1}:{items}")

def creatfile():
    try :
        readfileandfolder()
        name = input("Tell me the name of file u want to create : ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs :
             data = input("what you want to write in this file ")
             fs.write(data)
             print(f"FILE CREATED SUCCESSFULLY") 
        else:
            print("This file already exists")     
    except Exception as err:
        print(f" an error occured as {err}")

def readfile(): 
    try:
        readfileandfolder()
        name = input("Which file u want to read : ") 
        p = Path(name)
        if p.exists and p.is_file():
            with open (p,'r') as fs:
                data = fs.read()
                print(data)
            print("Read successfully")
        else:
            print("File does not exist")  
    except Exception as err:
        print(f"an error occured as {err}")     

def updatefile():
    try:
        readfileandfolder()
        name = input("Enter the file name u want to update : ")
        p = Path(name)
        if p.exists and p.is_file():
            print("Press 1 for change the file name : ")
            print("Press 2 for overwriting the data of your file : ")
            print("Press 3 for appending some content to your file : ") 

            res = int(input("Press your response : "))  
            if res == 1:
                name2 = input("Tell your new Filename : ")                  
                p2 = Path(name2)
                p.rename(p2)
            if res == 2:
                with open (p,'w') as fs:
                    data = input("Tell what you want to write this will overwrite your data: ")
                    fs.write(data)
            if res == 3:
                with open (p,'a') as fs:
                    data = input("Tell what you want to write this will append your data: ")
                    fs.write(" "+data) 
    except Exception as err:
        print(f"an error occured as {err}")  

def deletefile() :
    try:
        readfileandfolder()
        name = input("Enter which file you want to delete : ")
        p = Path(name)
        if p.exists and p.is_file():
            os.remove(p)
            print("File removed succesfully")
        else :
            print("No such file exist")  
    except Exception as err:
        print(f"an error occured as {err} ")          

print("Enter 1 for creating a file : ")
print("Enter 2 for reading  a file : ")
print("Enter 3 for updating a file : ")
print("Enter 4 for deleting a file : ")

check = int (input("Enter a number of your choice : "))
if check == 1:
    creatfile()
if check == 2:
    readfile()  
if check == 3:
    updatefile() 
if check == 4:
    deletefile()       
