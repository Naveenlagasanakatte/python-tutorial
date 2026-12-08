#def add(*a):
#    return sum(a)

#print(add(1,2,3,4,5,6,7,8,9))

def s_i(**details):
    for key,value in details.items():
        print(key,":",value)
        
s_i(name="a",age="1",id="001")