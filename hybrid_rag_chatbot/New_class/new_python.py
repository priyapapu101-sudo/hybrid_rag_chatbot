# name = "John"       # String
# age = 25            # Integer
# salary = 50000.50   # Float
# is_active = True    # Boolean

# print(", ".join([name, str(age), str(salary), str(is_active)]))
# print(type(age))

name = "John"       # String
age = 25            # Integer
salary = 50000.50   # Float
is_active = True    # Boolean

print(name, age, salary, is_active)
print(f"{name}, {age}, {salary}, {is_active}")

 


# #List:square brac #Tuple:round brac
# #Mutable    #Immutable
# #more memory usage #Less

# # fruits = ["Apple", "Banana", "Orange"]

# # Create a list
# fruits = ["apple", "banana", "orange"]

# # Add elements
# fruits.append("grapes")          # Add at the end
# fruits.insert(1, "mango")        # Add at index 1

# print(fruits)

# # Remove elements
# fruits.remove("banana")          # Remove by value
# fruits.pop()                     # Remove last element
# fruits.pop(1)                    # Remove by index

# print(fruits)

# # print(fruits[0])
# # print(fruits[-1])  #from last
# # print(fruits[1:2])


# #Tuple
# # fruits = ("Apple", "Banana", "Orange")
 
# # print(fruits[0])
# # print(fruits[1])



# # #Dict:
# # #Key value pairs
# # employee = {
# #     "name": "John",
# #     "age": 25,
# #     "city": "Chennai"
# # }
 
# # print(employee["name"])
# # #Nested dict
# # employees = {
# #     "emp1": {
# #         "name": "John",
# #         "age": 25,
# #         "salary": 50000
# #     },
# #     "emp2": {
# #         "name": "Mary",
# #         "age": 30,
# #         "salary": 70000
# #     }
# # }
 
# # print(employees)

# #Manipulations:
# # Create a dictionary
# student = {
#     "name": "John",
#     "age": 22
# }

# # Add elements
# student["city"] = "Chennai"
# student["course"] = "Python"

# print(student)

# # Remove elements
# student.pop("age")      # Remove by key
# del student["city"]     # Delete by key

# print(student)
# student["name"] = "Anu"

# print(student)

# # #Conditional statements
# # #Loops:

# # age = 18
 
# # if age > 18:
# #     print("Eligible to vote")
# # elif age==18:    #!= -->not equal to
# #     print("Check for voter id")
# # else:
# #     print("Not eligible")

# # #For loop: end->i-1
# # for i in range(5):
# #     print(i)   #o/p: 0 to 4   #

# # #While loop:   #when condition satisfied comes out of loop
# # count = 1
 
# # while count <= 5:
# #     print(count)
# #     count += 1   #count= count+1

# for i in range(1, 6):
#     if i == 3:
#         break   #
#     print(i)

# for i in range(1, 6):
#     if i == 3:
#         continue  #only 3 breaks(skip) 
#     print(i)
# for i in range(1, 6):
#     if i == 3:
#         pass      #1 to 5
#     print(i)

# # #Functions:
# Limit=10
# # def add(a, b):
#       Limit=10
# #     return a + b
 
# # # Example
# # result = add(10, 20)
# # print(result)

# def add(*args):  #unlimited no.of parameters(numbers)
#     total = 0
#     for num in args:
#         total += num
#     return total

# print(add(10, 20))
# print(add(1, 2, 3, 4))

# #unlimited no.of parameters(strings)
# def student_info(**kwargs):
#     for key, value in kwargs.items():   
#         print(key, ":", value)

# student_info(name="John", age=22, city="Chennai")

# #F string
# name = "John"
# age = 22

# print(f"My name is {name} and I am {age} years old")

# # #OOPS:
# # class Employee:
 
# #     def __init__(self, name, salary):    #init function
# #         self.name = name
# #         self.salary = salary
 
# #     def display(self):
# #         print(self.name, self.salary)
 
# # emp = Employee("John", 50000)
 
# # emp.display()

# #Inheritance:
# # Parent class
# class Animal:
#     def sound(self):
#         print("Animals make sound")

# # Child class
# class Dog(Animal):
#     def bark(self):
#         print("Dog barks")

# d = Dog()
# d.sound()   # inherited method
# d.bark()    # child method

# #Encapsulation  -->securing data
# class BankAccount:
#     def _init_(self):
#         self.__balance = 1000   # private variable

#     def get_balance(self):
#         return self.__balance

#     def deposit(self, amount):
#         self.__balance += amount

# acc = BankAccount()

# print(acc.get_balance())  # access via method
# acc.deposit(500)
# print(acc.get_balance())

# #Polymorphism
# class Animal:
#     def sound(self):
#         print("Animal makes sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# class Cat(Animal):
#     def sound(self):
#         print("Cat meows")

# # Polymorphism
# animals = [Dog(), Cat(), Animal()]

# for a in animals:
#     a.sound()

# #super keyword
# class Animal:
#     def _init_(self):
#         print("Animal constructor")

#     def sound(self):
#         print("Animal sound")

# class Dog(Animal):
#     def _init_(self):
#         super()._init_()   # calling parent constructor
#         print("Dog constructor")

#     def sound(self):
#         super().sound()      # calling parent method
#         print("Dog barks")

# d = Dog()
# d.sound()

# #Exception
# try:
#     a = 10
#     b = 0
#     print(a / b)
# except:
#     print("Error occurred")

# #Decorators
# def decorator(func):
#     def wrapper():
#         print("Before function")
#         func()
#         print("After function")
#     return wrapper

# @decorator
# def hello():
#     print("Hello world")

# hello()

# #Generators
# def my_gen():
#     yield 1
#     yield 2
#     yield 3

# g = my_gen()

# print(next(g))
# print(next(g))
# print(next(g))

# #async
# import asyncio  

# async def greet():
#     print("Hello")
#     await asyncio.sleep(2)   # waits without blocking
#     print("World")

# asyncio.run(greet())
