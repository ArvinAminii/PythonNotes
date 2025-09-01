# class Point:
#     def draw(self):
#         print("Draw")


# point1 = Point()

# print(type(point1))
# print(isinstance(point1, Point))
#!############################################ Result: class

# class Point:
#     default_color = "Red"

#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def draw(self):
#         return f"Point ({self.x}, {self.y})"


# point1 = Point(1, 2)
# point2 = Point(3, 4)
# point1.z = 10

# print(Point.default_color)
# print(point1.default_color)
# print(point2.default_color)
# print(point1.z)
# print(point1.x, " ", point1.y)
# print(point2.draw())
#!############################################ Result: class structure

# try:
#     file = open("app.py")
#     age = int(input("Age: "))
#     xfactor = 10 / age
# except (ValueError, ZeroDivisionError):
#     print("You did not enter a valid age!")
# else:
#     print("No exeption.")
# finally:
#     file.close()
# print("Amazing!!")

# with open("test.py") as my_file:
#     my_file.__exit__()
#     my_file.__exit__()
#!############################################ Result: try/exept , open/close file , with open... as...

# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author

#     def display_detail(self):
#         return (f"Title of the book is {self.title} by {self.author}")


# book1 = Book("12 Rules for Life", "Jordan Peterson")

# print(book1.title)
# print(book1.author)
# print(book1.display_detail())
#!############################################ Result: class(example)

# class Point:
#     default_color = "Red"

#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __str__(self):
#         return f"[[{self.x} X {self.y}]]"

#     @classmethod
#     def zero(cls):
#         return cls(0, 0)

#     def draw(self):
#         return f"Point ({self.x}, {self.y})"


# print(Point.zero())
# point1 = Point(1, 2)
# print(point1.zero())
#!############################################ Result: @classmethod/__str__

# class Point:
#     default_color = "Red"

#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __str__(self):
#         return f"({self.x} , {self.y})"

#     def __eq__(self, other):
#         return self.x == other.x and self.y == other.y

#     def __gt__(self, other):
#         return self.x > other.x and self.y > other.y

#     def __add__(self, other):
#         return Point(self.x + other.x, self.y + other.y)

#     def draw(self):
#         return f"Point ({self.x}, {self.y})"


# point1 = Point(10, 20)
# point2 = Point(1, 2)
# point3 = Point(1, 2)

# print(point1 > point2)
# print(point2 == point3)
# print(point1 + point2)
# print(id(point1))   #* id() shows the address of the code
#!############################################ Result: magic methods for class

# class TagCloud:
#     def __init__(self):
#         self.tags = {}

#     def add(self, tag):
#         self.tags[tag.lower()] = self.tags.get(tag.lower(), 0) + 1

#     def __getitem__(self, tag):
#         return self.tags.get(tag.lower(), 0)

#     def __setitem__(self, tag, count):
#         self.tags[tag.lower()] = count


# cloud = TagCloud()
# cloud.add("python")
# cloud.add("python")
# cloud.add("python")
# cloud.add("javascript")
# cloud["python"] = 10

# print(cloud.tags)
# print(len(cloud.tags))

# for item in cloud.tags:
#     print(item)
#!############################################ Result: {'python': 3, 'javascript': 1}

# class Car:
#     def __init__(self, make, modol, year):
#         self.make = make
#         self.modol = modol
#         self.year = year

#     def __str__(self):
#         return f"||A {self.year}, {self.make}, {self.modol}||"

#     def __eq__(self, other):
#         if isinstance(other, Car):
#             return self.make == other.make and self.modol == other.modol
#         else:
#             return "Invalid comparison"

#     def __gt__(self, other):
#         if isinstance(other, Car):
#             return self.make < other.make and self.modol < other.modol
#         else:
#             return "Invalid comparison"


# car1 = Car("Toyota", "Corolla", 2020)
# car2 = Car("Honda", "Civic", 2022)

# print(car1)
# print(car1 == car2)
# print(car1 > car2)

# print(car1 > 23)
# print(car1 == "||A {self.year}, {self.make}, {self.modol}||")
#!############################################ Result: Class(example)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age

#     def get_age(self):
#         return self.__age

#     def set_age(self, new_age):
#         if new_age > 0:
#             self.__age = new_age
#         else:
#             print("Age cannot be negative or zero!!")


# person1 = Person("Arvin", 23)
# person1.set_age(19)
# print(person1.get_age())
#!############################################ Result: get/set with if/else

# class Product:
#     def __init__(self, price):
#         self.__price = price

#     def get_price(self):
#         return self.__price

#     def set_price(self, new_price):
#         if new_price < 0:
#             raise ValueError("Price cannot be negative!!")
#         self.__price = new_price


# product1 = Product(100)
# print(product1.get_price())
# print(product1.set_price(20))
#!############################################ Result: get/set with raise

# class Product:
#     def __init__(self, price):
#         self.__price = price

#     @property
#     def price(self):
#         return self.__price

#     @price.setter
#     def price(self, new_price):
#         if new_price < 0:
#             raise ValueError("Price cannot be negative")
#         self.__price = new_price


# price1 = Product(100)
# price1.price = 20
# print(price1.price)
#!############################################ Result: get/set with decorators(@)

# class Animal:
#     def __init__(self):
#         self.age = 1

#     def eat(self):
#         print("Eat")


# class Mammal(Animal):
#     def walk(self):
#         print("Walk")


# class Fish(Animal):
#     def swim(self):
#         print("Swim")


# shark = Fish()
# print(shark.eat())
# print(shark.age)

# print(issubclass(Mammal, object))    #* to check if sub class exists in base class
#!############################################ Result: Base class and Sub class

# class Animal:
#     def __init__(self):
#         print("Animal constructer")
#         self.age = 1

#     def eat(self):
#         print("Eat")


# class Mammal(Animal):
#     def __init__(self):
#         super().__init__()
#         self.weight = 2
#         print("Mammal constructer")

#     def walk(self):
#         print("Walk")


# class Fish(Animal):
#     def swim(self):
#         print("Swim")


# cow = Mammal()
# print(cow.age)
#!############################################ Result: super() in sub class

# from abc import ABC, abstractmethod


# class Invalid(Exception):
#     pass


# class Stream:
#     def __init__(self):
#         self.opened = False

#     def open(self):
#         if self.opened:
#             raise Invalid("The stream is already opened!")
#         self.opened = True

#     def close(self):
#         if not self.opened:
#             raise Invalid("The stream is already closed!")
#         self.opened = False

#     @abstractmethod
#     def read(self):
#         pass


# class FileStream(Stream):
#     def read(self):
#         print("Reading data from file!")


# class NetworkStream(Stream):
#     def read(self):
#         print("Reading data from network!")


# class MemoryStream(Stream):
#     def read(self):
#         print("Reading data from memory!")


# x = MemoryStream()
# print(x.read())
#!############################################ Result: example of open/close files

# from abc import ABC, abstractmethod


# class UIControl(ABC):
#     @abstractmethod
#     def draw(self):
#         pass


# class TextBox(UIControl):
#     def draw(self):
#         print("TextBox!!")


# class DropDownList(UIControl):
#     def draw(self):
#         print("DropDownList!!")


# def draw(controls):
#     for control in controls:
#         control.draw()


# list1 = DropDownList()
# text1 = TextBox()
# # draw(list1)
# # draw(text1)
# draw([list1, text1, list1, text1])   #* for useing this we need a for in our function
#!############################################ Result: Polymorphism

# class Text(str):
#     def duplicate(self):
#         return self + self


# class TrackableList(list):
#     def append(self, object):
#         print("Append called!")
#         super().append(object)


# list1 = TrackableList()
# list1.append(1)
# print(list1)
#!############################################ Result: changing method in class

# from abc import ABC, abstractmethod


# class Vehicle(ABC):
#     def __init__(self, brand, modol, year):
#         self.brand = brand
#         self.modol = modol
#         self.year = year

#     @abstractmethod
#     def start_engin(self):
#         pass

#     def get_info(self):
#         return f"{self.year}, {self.brand}, {self.modol}"


# class Car(Vehicle):
#     def __init__(self, brand, modol, year, num_dors):
#         super().__init__(brand, modol, year)
#         self.num_dors = num_dors

#     def start_engin(self):
#         return f"{self.get_info()} engin started!!"

#     def open_trunk(self):
#         return "the trunk is open!!"


# class Bike(Vehicle):
#     def __init__(self, brand, modol, year, has_sidecar):
#         super().__init__(brand, modol, year)
#         self.has_sidecar = has_sidecar

#     def start_engin(self):
#         return f"{self.get_info()} engin started!!"

#     def flat_tire(self):
#         return "the tire is flat!!"


# bike1 = Bike("BMW", "R595", 2022, True)
# car1 = Car("honda", "rb55", 1999, 4)
#!############################################ Result: an overall example of class
