# WAP to print Grades:
# Grade A: if marks is beteween 76 and 100
# Grade B: if marks is beteween  51 and 75
# Grade C: if marks is beteween 26 and 50
# Grade D: if marks is beteween 0 and 25
# Write a Python program to check if a number is positive, negative, or zero.
# Write a Python code to check if a number is even or odd
# Write a Python program to find the maximum of three numbers



# marks=int(input("Enter the Marks::    "))

# if(marks>=76 and marks<=100):
#     print("Grade A")
# elif(marks>=51 and marks<=75):
#     print("Grade B")
# elif(marks>=26 and marks<=50):
#     print("Grade C")
# elif(marks>=0 and marks<=25):
#     print("Grade D")
# else:
#     print("Invalid Marks")


# # Write a Python program to check if a number is positive, negative, or zero.

# num=int(input("Enter the Number::    "))

# if(num>0):
#     print("Number is positive ")
# elif(num<0):
#     print("Number is negative ")
# else:
#     print("Number is zero" )



# # Write a Python code to check if a number is even or odd

# num=int(input("Enter the Number::    "))

# if(num%2==0):
#     print("Number is even ")
# else:
#     print("Number is odd ")



# Write a Python program to find the maximum of three numbers


num1=int(input("Enter the First Number::    "))
num2=int(input("Enter the Second Number::    "))
num3=int(input("Enter the Third Number::    "))

if num1>num2 and num1>num3:
    print("First number is Greatest")
elif num1>num2 and num1>num3:
    print("Second number is Greatest")
else:
    print("Third 3 is greatest")