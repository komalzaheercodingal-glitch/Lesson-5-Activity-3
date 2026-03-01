# Write a Python program to create a calculator. Create individual functions for different operators - addition, subtraction, division, multiplication and return the output value.

def add(num1, num2):
    return num1+num2
def sub(num1, num2):
    return num1-num2
def mul(num1, num2):
    return num1*num2
def div(num1, num2):
    return num1/num2

num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter number 2 : "))

print("The Addition of the two numbers is : ", add(num1, num2))
print("The Subtraction of the two numbers is : ", sub(num1, num2))
print("The Multiplication of the two numbers is : ", mul(num1, num2))
print("The Division of the two numbers is : ", div(num1, num2))

