items=["bru","milk","bread","eggs"]
print(items)

items.pop()# remove the last item from the list
print(items)

items.append("butter")# add an item to the list at the last
print(items)

items.remove("milk")# remove an item from the list
print(items)

items.insert(1,"milk")# add an item to the list at a specific index
print(items)

''' items.clear()# remove all items from the list
    print(items)'''
    
items[0]="tea"# change an item in the list
print(items)

#string slicing
items[::2]# print every second item in the list
print(items[::2])

L=[100,200,300,400,500]
print(L[0:4])# print items from index 0 to 3

Num = [1,2,10,3,12,4,13,19,5,10,6,7,8,9]
print(sorted(Num))# sort the list in ascending order

# Matrix
M=[[1,2,3],
   [4,5,6],
   [7,8,9]]
print(M)
print(type(M))

