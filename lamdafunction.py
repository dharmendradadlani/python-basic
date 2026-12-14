a=lambda x,y: print(x*y)
a(2,3)


# Write a Python program to sort tuples using Lambda.
# Write a Python program to square and cube every number in a given list of integers using Lambda
# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
# Write a Python program to add two given lists using map and lambda.


# Write a Python program to square and cube every number in a given list of integers using Lambda

numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, numbers))
cube = list(map(lambda x: x ** 3, numbers))

print("Squared",squared)  # Output: [1, 4, 9, 16]
print("Cubes:", cube)  # Cubes: [1, 8, 27, 64]


# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.


numbers = [1, 2, 3, 4, 5]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

print(even_numbers)
print(odd_numbers)


# Write a Python program to add two given lists using map and lambda.

a = [1, 2, 3, 4, 5]
b = [10, 20, 30, 40, 50]

c = list(map(lambda x, y: x + y, a, b))
print("Sum of Two lists:", c)


# Write a Python program to sort tuples using Lambda.

t=(10,20,40,30,5,0)
a=list(t)

print(a)
c=sorted(a,key=lambda x:x)
print(c)
print(tuple(c))
