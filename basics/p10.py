#for i in range(1,11,):
    #for j in range(1,11):
     #   print(    i," X ", j ," = ",i*j , )
    #print("_",)   
    
for i in range(1,11):
    print("Table of ",i)
    
for j in range(2,101,2):
    print(j,end=" ")
    
cities = ["","Bangalore","Mysore","Mangalore","Udupi"]
for c in cities:
    print("I am from :",c)
    
S = "Naveen L Agasanakatte"
for index,s in enumerate (S):
    print(s,end=" ")
    print("Index of ",s,"is :",index)
    
l = [12,34,56,78,90]
for index,li in enumerate(l):
   # print(li,end=" ")
    print("Index of ",li,"is :",index)
    
d = {"name":"Naveen",
     "age":20, 
     "weight":60.5}
print(d)
for key,value in d.items():
    print("",key,":",value)
