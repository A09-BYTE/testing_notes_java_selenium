# class Factory:
#     a = 12 # attribute
      
#     def hello(self): #method
#         print("How are you ? ")

# obj = Factory()
# obj.hello() 
# print(obj.a)

class Factory:
    def __init__(self,material,zips,pockets):
        self.material = material
        self.zips = zips
        self.pockets = pockets

    def dikhao(self):
        print(f"Your object details are {self.material},{self.zips},{self.pockets}")

Zouk = Factory({"Material":"Leather"},{"zip":3},{"Pocket":2})  
Campus = Factory({"Material":"Nylon"},{"Zip":5},{"Pocket":4})   

Zouk.dikhao()
Campus.dikhao()
