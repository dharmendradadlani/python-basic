# Exercise 1: Basic Set Operations
# Exercise 2: Clear All Elements
# Exercise 3: Find the Length of a Set
# Exercise 4: Check if a Set is Empty
# Exercise 5: Union of Sets
# Exercise 6: Intersection of Sets
# Exercise 7: Difference of Sets
# Exercise 8: Symmetric Difference
# Exercise 9: Find Max and Min
# Exercise 10: Sum of Set Elements


#  Exercise 2: Clear All Elements

a={10,20,30,40,'Dharmendra',True, False}
print(a)
a.clear()
print(a)

# Exercise 3: Find the Length of a Set
a={10,20,30,40,'Dharmendra',True, False}
print(len(a))

# Exercise 4: Check if a Set is Empty
a={10,20,30,40,'Dharmendra',True, False}
b={}

if(len(b)!=0):
    print("set is not empty")
else:
    print("set is empty")


# Exercise 5: Union of Sets

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

c=a.union(b)
print(c)


# Exercise 6: Intersection of Sets
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

c=a.intersection(b)
print("Intersection of Sets",c)

# Exercise 7: Difference of Sets

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

c=a-b
print("Difference",c)


# Exercise 8: Symmetric Difference


a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

c=a.symmetric_difference(b)
print("symmetric_difference",c)

# Exercise 9: Find Max and Min

a = {1, 2, 3, 4, 5, 6, 10, 20, 100}

print("Minimum of set is ", min(a))
print("Maximum of Set is ", max(a))



# Exercise 10: Sum of Set Elements

a = {1, 2, 3, 4, 5, 6, 10, 20, 100}
print("Sum of Set is ", sum(a))