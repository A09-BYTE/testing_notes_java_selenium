def duplicate_list(a):
    
    list1=[]
    for i in a:
        if i not in list1 and a.count(i)>1:
            list1.append(i)
    return list1

a = [1,1,1,3,3,3,4,4,2,2,2,5,6,6]   
duplicates = duplicate_list(a)
print("The duplicate elements in the list are:", duplicates)


    

