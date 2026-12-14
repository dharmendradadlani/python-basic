# Exercise 1: Basic Dictionary Operations
# Exercise 2: Dictionary Operations
# Exercise 3: Dictionary from Two Lists
# Exercise 4: Clear Dictionary
# Exercise 5: Merge Dictionaries
# Exercise 6: Access Nested Dictionary
# Exercise 7: Access ‘history’ Key From a Nested Dictionary
# Exercise 8: Initialize Dictionary with Default Values
# Exercise 9: Rename a Key of Dictionary
# Exercise 10: Delete a List of Keys


# Exercise 1: Basic Dictionary Operations
# Exercise 2: Dictionary Operations


a={"Name":"Dharmendra",
   "Age":35,
   "Zip Code":382480}
print(a)

a["Name"]="Dharmendra Dadlani"
print(a)

a["city"]="Ahemedabad"
print(a)

a.pop("city")
print(a)

a.clear()
print(a)


# Exercise 3: Dictionary from Two Lists
a=["Name","Age","City","Zip"]
b=['Dharmendra',35,'Ahmedabad',382480]

c={i:j for i,j in zip(a,b) }
print(c)


# Exercise 4: Clear Dictionary

a={"Name":"Dharmendra",
   "Age":35,
   "Zip Code":382480}
print(a)
a.clear()
print(a)


# Exercise 5: Merge Dictionaries

a={"Name":"Dharmendra",
   "Age":35,
   "Zip Code":382480}


b={"City":"Ahmedbad",
   "State":"Gujarat"}

c={**a,**b}
print("Merging dictionary",c)



# Exercise 6: Access Nested Dictionary
person={"name":"Carol","address":{"city":"Paris","zip":"382544"}}

print(person["address"]["city"])
print(person["address"]["zip"])


# Exercise 7: Access ‘history’ Key From a Nested Dictionary

person={"name":"Carol","address":{"city":"Paris","history":"Test"}}
print(person["address"]["history"])


# Exercise 8: Initialize Dictionary with Default Values

a=["Red","Yellow","Green","Orange"]
b=2
c=dict.fromkeys(a,b)
print(c)

# Exercise 9: Rename a Key of Dictionary

a={"Name":"Dharmendra",
   "Age":35,
   "Zip Code":382480}

a["First Name"]=a.pop("Name")
print(a)


# Exercise 10: Delete a List of Keys

a={"Name":"Dharmendra",
   "Age":35,
   "Zip Code":382480}
print(a)
b=["Age","Zip Code"]
for i in b:
    a.pop(i)
    
print(a)
