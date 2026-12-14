# WAP to define a function for sum, difference, multiplication and division
# WAP to print the even number from a range by defining functions
# 1. Write a Python function to find the maximum of three numbers.
# 2. Write a Python function to sum all the numbers in a list.
# 3. Write a Python function to multiply all the numbers in a list.
# 4. Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
# 5. Write a Python program to print the even numbers from a given list.


# # WAP to define a function for sum, difference, multiplication and division

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# def addition(a, b):
#     return a + b

# def substraction(a, b):
#     return a - b

# def multiplication(a, b):
#     return a * b

# def division(a, b):
#     if b != 0:
#         return a / b
#     else:
#         return "Division by zero is not allowed"


# print("Addition:", addition(a, b))
# print("Difference Between Numbers:", substraction(a, b))
# print("Multiplication of Numbers:", multiplication(a, b))
# print("Division of Numbers:", division(a, b))

# # WAP to print the even number from a range by defining functions


# start = int(input("Enter start number: "))
# end = int(input("Enter end number: "))

# def even(start, end):
#     for i in range (start, end+1):
#         if i % 2 == 0:
#             print(i)

# even(start,end)

# 1. Write a Python function to find the maximum of three numbers.


# a = int(input("Enter a number: "))
# b = int(input("Enter b number: "))
# c = int(input("Enter c number: "))

# def max(a,b,c):
#     if a>b and a>c:
#         print("A is Maximum Number")
#     elif b>a and b>c:
#         print("B is Maximum")
#     else:
#         print("C is Maximum")


# # max(a,b,c)


# # 2. Write a Python function to sum all the numbers in a list.

# # value=[2,3,4,5,6,8]

# def ListSum(value):
#     sum=0
#     for i in value:
#         sum=sum+i
#     print(sum)

# ListSum([2,3,4,5])


# # 3. Write a Python function to multiply all the numbers in a list.


# def ListSum(value):
#     mul=1
#     for i in value:
#         mul=mul*i
#     print(mul)

# ListSum([2,3,4,5])

#  4. Write a Python function to calculate the factorial of a number (a non-negative integer).The function accepts the number as an argument.

def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial is:", fact)

factorial(4)


# 5. Write a Python program to print the even numbers from a given list.

def print_even(numbers):
    for i in numbers:
        if i % 2 == 0:
            print(i)

numbers = [10, 15, 20, 25, 30, 35, 40]
print("Even numbers:")
print_even(numbers)