from math import sqrt
n=36
f=[]
for i in range(1,int(sqrt(n))+1):
    if n%i==0:
        f.append(i)
        if n//i !=i:
            f.append(n//i)
f.append(n)
print(f)