# my_list = ["Apple", "Orange", "Banana"]

# for index, value in enumerate(my_list):
#     print(value, "==>", index)
#!############################################## Result: enumerate
# my_list = ["Apple", "Orange", "Banana"]

# my_list.append("Carrot")
# my_list.insert(1, "Coconut")

# my_list.pop(1)
# my_list.remove("Orange")
# del my_list[0:2]
# my_list.clear()

# print(my_list)
#!############################################# Result: append/insert/pop/remove/clear
# my_list = ["Apple", "Orange", "Banana"]

# print(my_list.count("Apple"))
# if "Orange" in my_list:
#     print(my_list.index("Orange"))
# else:
#     print("Not found")
#!############################################# Result: count/index
# numbers = [3, 51, 2, 8, 10, 6]

# # numbers.sort(reverse=True)
# # print(numbers)

# print(sorted(numbers))
#!############################################# Result: sort/sorted
# items = [
#     ("Ali", "Darvishi", 20),
#     ("Sedna", "Mohammadi", 15),
#     ("Setaya", "Hajati", 14)
# ]


# items.sort(key=lambda item: item[2])

# print(items)
#!############################################# Result: lambda

# items = [
#     ("pro1", 18),
#     ("pro2", 9),
#     ("pro3", 12)
# ]
# prices = []
# for item in items:
#     prices.append(item[1])

# prices = list(map(lambda item: item[1], items))
# prices = [item[1] for item in items]
# print(prices)

# filtered = list(filter(lambda item: item[1] >= 10, items))
# filtered = [item for item in items if item[1] >= 10]

# print(filtered)
#!############################################# Result: List Comprehension

# x = [num for num in range(2, 21) if num % 2 == 0 and num != 10]

# print(x)
#!############################################# Result: [2, 4, 6, 8, 12, 14, 16, 18, 20]

# name = "Arvin Amini"
# x = [char for char in name.upper() if char != " "]

# print(x)
#!############################################# Result: ['A', 'R', 'V', 'I', 'N', 'A', 'M', 'I', 'N', 'I']

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# x = [number ** 2 if number % 2 == 0 else number ** 3 for number in numbers]

# print(x)
#!############################################ Result: [1, 4, 27, 16, 125, 36, 343, 64, 729, 100]

# print(["Hello" for _ in range(5)])
#!############################################ Result: ['Hello', 'Hello', 'Hello', 'Hello', 'Hello']

# name = "Ali Darvishi"
# print([1 if num == " " else 0 for num in name])
# print([0 if num != " " else 1 for num in name])
#!############################################ Result: [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]

# my_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# # result = [x**2 for sub_list in my_list for x in sub_list]
# # print(result)
#!############################################ Result: [1, 4, 9, 16, 25, 36, 49, 64, 81]

# result = zip("abd", list1, list2, list3, [18, 19, 20])
#!############################################ Result: How to zip lists

# x = "a"
# y = "b"
# print(f"{x}--{y}--{x}")
#!############################################ Result: a--b--a

# from array import array
# numbers = array("f", [1, 2, 3])
# numbers.append(7)
# print(numbers)
#!############################################ Result: array('f', [1.0, 2.0, 3.0, 7.0])

# from array import array
# numbers = array("f", [1, 2, 3])
# for index, value in enumerate(numbers):
#     numbers[index] = value + 0.7

# for num in numbers:
#     print(f"{num:.1f}")
#!############################################ Result: 1.7, 2.7, 3.7

# numbers = {1, 2, 3, 4, 5}
# numbers.add(6)
# numbers.remove(2)
# print(numbers)

# first = {1, 2, 3, 4}
# second = {1, 5}
# print(first | second)
# print(first & second)
# print(first ^ second)
# print(first - second)
# print(second - first)
#!############################################ Result: examples of set{}

# state = {"Arvin": True, "Amini": True, "teacher": False}
# myself = dict(name="Arvin", sir_name="Amini", age=23)

# myself["name"] = "Aryan"
# myself["job"] = "student"

# print(myself)
# print(state)

# if "name" in myself:
#     print(myself["name"])

# print(myself.get("age"))

# for x in myself.items():
# print(x)
#!############################################ Result: examples of dictionary

# values = {}
# for key, value in enumerate(range(5)):
#     values[key] = value

# #* Or: values = {number: number * 2 for number in range(5)}
# print(values)
#!############################################ Result: dictionary Comprehension

# from sys import getsizeof
# value1 = (number for number in range(100))
# print("gen", getsizeof(value1))

# value2 = [number for number in range(100)]
# print("list", getsizeof(value2))
#!############################################ Result: tuple Comprehension and getsizeof

# first = [1, 2]
# second = [3, 4]
# values = ["a", *first, "ali", *second]
# print(values)
#!############################################ Result: ['a', 1, 2, 'ali', 3, 4]

# first = {"x": 1}
# second = {"x": 10, "y": 2}
# values = {**first, **second, "z": 12}
# print(values)
#!############################################ Result: {'x': 10, 'y': 2, 'z': 12}

# sentence = "This is a common interview question"

# char_frequency = {}
# for char in sentence:
#     if char in char_frequency:
#         char_frequency[char] += 1
#     else:
#         char_frequency[char] = 1


# print(sorted(char_frequency.items(), key=lambda kv: kv[1], reverse=True,)[0])
#!############################################ Result: the highest number of char in sentence
