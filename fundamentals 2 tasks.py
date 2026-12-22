#Exercise1.
#Print Statement:
#Write a Python program that prints your name.2.
name ="vijaya"
print("print my name:",name)
#Write a program that prints a pattern using multiple print statements.
print("****")
print("****")
print("****")
print("****")

2.
"""Comments:
Create a Python script with both single-line and multi-line commentsexplaining the purpose of the script
create a program to check the given number is even or odd."""
#store a number
num = 10
#to check the num is divisible by 2.
if num %2 == 0:
    print("The number is  even")
else:
    print("The number is odd") 
print("using single line ,multiline comments to print even or odd numbers ") 
#Create a Python script for a simple task and add comments toexplain each step.
#programme for student marks
#store student name
name = "Balaji"
#store marks
marks = 85
#print student details
print("Name:",name)
print("Marks:",marks)

"""""
3.
Data Structures & Data Types:
Define a list containing three different data types.
Define a set containing employee id’s. """""
#list containing 3 data types
my_list = [24,56.7,(1,2,3)]
print("List containing 3 data types:",my_list)

#set containing employee id's
employee_ids = {123,456,789}
print("set containing employee id's:",employee_ids)

#Implement a program that uses a dictionary to store informationabout a book (title, author, publication year).
book = {
    "title":"Pyhton programming",
    "author":"John smith",
    "publication year": 2024
    }
print("Title:",book["title"])
print("Author:",book["author"])
print("Publication year:",book["publication year"])

"""""
4.
String Operations:
Concatenate two strings and print the result"""""
user_name1 = "Python"
user_name2 = "Life"
result = user_name1+ " "+user_name2
print("concatination of two strings is:",result)

#Write a program to take two names as input and print them together.
first_name = input("Enter first name:")
last_name = input("Enter last name:")
Full_Name = first_name + last_name
print("Full Name:",Full_Name)

#Write a python program that takes a string as input ( 35 ) and returnfloat value.
string_value = input("Enter user_data:")
float_value = float(string_value)
print("float_value:",float_value)




"""""
5.
Python Keywords:
Create a variable with a name that is a Python keyword. What happens?observation..
class = "vijaya"
print(class)
#The program gives a SyntaxError because class is a reserved Python keyword."""

"""""
6.
Python Variables:
Declare two variables, one storing an integer and the other a string.Print their values."""""
roll_number = 18
print("roll _number=",roll_number)
name = "vijaya lakshmi"
print("name=",name)

""""
7.
Type Conversions:
Convert a float to an integer and print the result.
Convert an integer to a string and display the output"""
height = 4.8
intiger_value  =  int (height)
print ("Float value:",height)
print("Intiger value:",intiger_value)

age = 26
str_value = str(age)
print("Intiger_value:",age)
print("string_value:",str_value)

#Create a program that takes user input for their age, converts it toan integer, adds 5, and then prints the result.
age = input("Enter your age:")
result = int(age)+5
print(result)

"""""
8.
Simple Input & Output:
Take the user's age as input and print a message using that input."""""
user_age = input("Enter your age:")
print("your age is:",age)

#Build a calculator program that takes two numbers as input andperforms the arithmetic operation
num_1= int(input("Enter first number:"))
num_2 = int(input("Enter second number:"))
addition = num_1+num_2
subtraction = num_1-num_2
multiplication = num_1*num_2
division = num_1/num_2

print("Addtion:",addition)
print("Subtraction:",subtraction)
print("Multiplication:",multiplication)
print("Division:",division)


