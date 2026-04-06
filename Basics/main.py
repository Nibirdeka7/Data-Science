# print("Nibir Deka")

# v = 34j
# print(type(v))

# s = 'qwilh1389ry8odbqio17e9pj   po'
# print(type(s))

# a = "Nibir Deka"
# print(a[::])

# age = int(input("Enter your age: "))
# print(age)

# print(45<=45)

# print(ord("A"))

# for i in range(1, 11, 1):
#     print(i)
# n = 11
# for i in range(1, n):
#     print(f"{n} * {i} = {n*i}")


# import random


# num = random.randint(1, 1099)
# print(num)

# def hello(name):
#     print(f"Hello, {name}!")

# hello("Nibir")

# def isPalin(st):
#     rev = ""
#     for i in range(len(st)-1, -1, -1):
#         rev += st[i]

#     if rev == st:
#         print(f"{st} is a palindrome.")
#     else:
#         print(f"{st} is not a palindrome.")

# isPalin("nibin")

# l = [12,16,13,19,17]
# largest = l[0]
# sec_largest = l[0]

# for i in l:
#     if i > largest:
#         sec_largest = largest
#         largest = i
#     elif i > sec_largest:
#         sec_largest = i


# print(sec_largest, largest)

# a = (1,)
# print(type(a))

# a = {1, 8, 9, "hello", 3, 4, 5, 6}
# for i in a: 
#     print(i)

# a = {1, 3, 4, 5, 6}
# b = {3, 4, 5, 6, 7}

# b -= a
# print(b)

# a = int(input("Enter a number: "))
# try:
#     print(10/a)

# except Exception as err:
#     print("An error occurred:", err)

# else:
#     print("No error occurred.")
# finally:
#     print("This will always be executed.")
# print("Program continues...")


# r = open("abc.txt", "a")
# r.write("Hello, World!\n")
# r.close()


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# obj = Person("Nibir", 20)
# obj.greet()


# class Student:
#     name = "lion"
#     def __init__(self, age):
#         self.age = age
#     def show(self):
#         print(f"Age: {self.age}")
#     @classmethod
#     def change_name(cls, new_name):
#         cls.name = new_name
