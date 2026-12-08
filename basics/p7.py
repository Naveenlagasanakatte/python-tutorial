#Dictionary
dict ={
    "key1":"value1",
    "milk":"1 litre",
    "tea":"250g"
    
}
dict["name"]="naveen"
dict.pop("key1")
#pop the key value pair

print(dict.items())
#print the key value pair

dict.get ("naveen")
#get the value of the key

print(dict.keys())
##.keys() method returns a view object that displays a list of all the keys in the dictionary.


print(dict.values())
#.values() method returns a view object that displays a list of all the values in the dictionary.
print(dict)
