#Create a Python script with both single-line and multi-line comments explaining the purpose of the script.
#calculate sum of two numbers-single line
print("This is a single line comment")
print("This is multiline comment")
#this programme takes two numbers and print their sum
a = int(input("enter first number:"))
b = int(input("enter second number:"))
#adding two numbers
sum = a+b
#print sum
print("the sum is :",sum)


#Declare two variables, one storing an integer and the other a string. Print their values.
product_code = 123
print("Intiger variable:",type(product_code))
name = "vijaya"
print("string variabke:",type(name))

#Write a program that prints a pattern using multiple print statements
#star pattern
print("*")
print("**")
print("***")
print("****")
#number pattern
print("1")
print("12")
print("123")
print("1234")

#Create a Python script for a simple task and add comments to explain each step.
#calculate the area  of the triangle
#step-1-get lenth  from the user
length = float(input("enter the lenght:"))
#step-2-get the width from thr user
width = float(input("enter the width:"))
#step-3 -calculate the area
area = length*width
#print result
print("area of the rectangle=",area)

#Create variables of different data types(int,float,str) and print their values.
#int
age = 45
print("Age=:",age)

#float
height = 4.8
print("Height=:",height)

#string
user_name ="vijaya"
print("user_name=:",user_name)

#Determine the data type of a variable.
product_code = 999
print("The data type of product code is:",type(product_code))

height = 8.8
print("The data type of height is:",type(height))

user_data = "12345"
print("The daata type of user data is:",type(user_data))

#Display the memory addresses
# The memory addresses of x and y employee_id = 10person_age = 10
employee_id = 10
print(id(employee_id))
person_age = 10
print(id (person_age))

#Create a program that takes user age = “35”, converts it to an integer, and then prints the result type.
user_age = "35"
sample = int(user_age)
print(sample)

#Concatenate two strings and print the result.
first_name = "vijaya"
second_name = "lakshmi"
Name = first_name + second_name
print(Name)
