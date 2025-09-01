# high_income = True
# good_credit = True
# criminal = False
# if (high_income or good_credit) and not criminal:
#     print("eligible")
# else:
#     print("not eligible")
#!############################################# Result: if/else example
# age = 31
# massage = "eligible" if age >= 18 and age < 30 else "not eligible"
# print(massage)
#!############################################# Result: if/else example
# for number in range(9):
#     if number == 3:
#         print(number * "-")
#     else:
#         print(number * "*")
# else:
#     print("done!")
#!############################################# Result: if/else example
# number = 100
# while number > 0:
#     print(number)
#     number //= 2
#!############################################# Result: while loop
# command = ""
# while True:
#     command = input(">>>")
#     print("Echo:", command)
#     if command == "quit":
#         break
#!############################################# Result: input
# command = ""

# while command.lower() != "quit":
#     command = input(">>>")
#     print("Echo:", command)
#!############################################# Result: input
# count = 0
# for number in range(1, 20):
#     if number % 2 == 0:
#         count += 1
#         print(number)
# print(f"we have {count} even numbers")
#!############################################# Result: even numbers
# count = 0
# while count < 10:
#     print("Hello")
#     count += 1
#!############################################# Result: while
# total = 0
# for number in range(1, 11):
#     total += number
# print(total)
#!############################################# Result: for/range
# number = 5
# factorial = 1
# for num in range(1, number + 1):
#     factorial *= num
# print(factorial)
#!############################################# Result: factorial
# number = -88
# if number > 0:
#     print("pasitive")
# elif number < 0:
#     print("negative")
# else:
#     print(int("0"))
#!############################################# Result: if/else
# for number in range(1, 20):
#     if number > 1:
#         for num in range(2, number):
#             if number % num == 0:
#                 break
#         else:
#             print(number)
#!############################################# Result: primal numbers
# number = 123456
# reverse_number = 0
# while number > 0:
#     digit = number % 10
#     reverse_number = reverse_number * 10 + digit
#     number //= 10
# print(reverse_number)
#!############################################# Result: reverseing
# my_list = [1, 2, 4, 5]
# for number in my_list:
#     if number == 3:
#         print("found it!")
#         break
# else:
#     print("Not found")
#!############################################ Result: for loop
# number = 1
# total = 0
# while number < 20:
#     total += number
#     number += 1

# print(total)
#!########################################### Result: sum using while


# def sum(number1, number2):
#     return number1 + number2


# print(sum(12, 3))
#!########################################### Result: sum using function
# def multiply(*numbers):
#     total = 0
#     for number in numbers:
#         total += number
#     return total


# print(multiply(10, 20, 30, 40, 50, 60))
#!############################################ Result: multiply
# def fizz_buzz(*numbers):
#     for number in numbers:
#         if number % 3 == 0 and number % 5 == 0:
#             return "Fizz_Buzz"
#         elif number % 3 == 0:
#             return "Fizz"
#         elif number % 5 == 0:
#             return "Buzz"
#         else:
#             return number


# print(fizz_buzz(88))
#!############################################# Result: Fizz_buzz

# try:
#     file = open("app.py")
#     age = int(input("Age: "))
#     xfactor = 10 / age
# except (ValueError, ZeroDivisionError):
#     print("You did not enter a valid age!!!")
# else:
#     print("No exception.")
# finally:
#     file.close()

# print("Ejra edame darad!!!")
#!############################################# Result: try/expect
