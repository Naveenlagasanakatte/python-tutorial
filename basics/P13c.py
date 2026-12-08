#nested function

def cal(a,b):
    def add(a,b):
        print(a+b)
    def sub(a,b):
        print(a-b)
    def mul(a,b):
        print(a*b)
    def div(a,b):
        print(a/b)
    add(a,b)
    sub(a,b)
    mul(a,b)
    div(a,b)
    
cal(10,2)