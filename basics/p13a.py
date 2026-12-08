#lambda

#add =lambda a,b :a+b
#print(add(1,3))


#double= lambda a:a*2
#print(double(2))
Students=[]
l_d=[
    {"name":"nav","age":21},
    {"name":"kar","age":19},
    {"name":"mar","age":20},
    ]
l_d.sort(key=lambda x:x["age"])
print(l_d)