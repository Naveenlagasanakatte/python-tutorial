##recursion
#def greet():#
#    print("hello")
#    print("",end="")
#    
#   print("",end="")
    
#greet()


def foc(n):
    if n==1:
        return 1
    return n*foc(n-1)
print(foc(5))