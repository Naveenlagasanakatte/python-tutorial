S="12345abc6789"
sum=0
for num in S:
    if num.isdigit():
        sum=sum+int(num)
    
print(sum)