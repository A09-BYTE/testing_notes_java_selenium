a = int(input("Enter a number :"))
try:
    print(10/a)
except Exception as err:
    print(f"can divide cause of {err} ")

print("Division completed")