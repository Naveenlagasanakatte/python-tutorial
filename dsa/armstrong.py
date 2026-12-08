n=153
num =n
nod=len(str(n))
result=0
while num>0:
    ld=num%10
    result=result+(ld**nod)
    num=num//10
print(result,"=",n)
