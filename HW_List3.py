
# Exercise 3. Sum and Average of All Numbers in a List
# Exercise 4. Find Maximum and Minimum from List
# Exercise 5. Calculate the Product of All Elements
# Exercise 6. Count Even and Odd Numbers
# Exercise 7. Reverse a List
# Exercise 8. Sort a List of Numbers
# Exercise 9. Create a Copy of a List
# Exercise 10. Combine Two Lists


# Exercise 3. Sum and Average of All Numbers in a List

a=[10,20,30,40,50]
Total=sum(a)
print("Sum of all numebers are ::  ",Total)
n=len(a)
print(n)

average=Total/n

print("Average of Numbers ::",average)


# Exercise 4. Find Maximum and Minimum from List
a=[100,200,300,400,800,500,10]

print('Maximum number is ::',max(a))
print('Minnimum number is ::',min(a))


# Exercise 5. Calculate the Product of All Elements
a=[2,3,4,5]
print(len(a))
product=1
for i in a:
    product=product*i

print("Product is ", product)


# Exercise 6. Count Even and Odd Numbers

num=[1,2,3,4,5,6]
even=0
odd=0

for i in num:
    if i % 2 == 0:
         even=even+1
    else:
        odd=odd+1


print("Even numbers count:", even)
print("Odd numbers count:", odd)


# Exercise 7. Reverse a List

a=[1,2,3,4,5,6]
a.reverse()
print("Reverse Number", a)

# Exercise 8. Sort a List of Numbers

a=[1,2,10,7,4,5,6]
a.sort()
print("sorted Number", a)


# Exercise 9. Create a Copy of a List

a = [2, 3, 4, 5]
b=a.copy()
print("orginal number", a)
print("Copied value is",b)

# Exercise 10. Combine Two Lists

a = [1, 2, 3, 4]
b = [5, 6, 7, 8]

c = a + b

print("Combined List:", c)


