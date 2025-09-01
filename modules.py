# from collections import namedtuple
# import sys

# Point = namedtuple("Point", ["x", "y"])

# point1 = Point(x=1, y=2)
# point2 = Point(x=1, y=2)

# print(point1 == point2)
# print(sys.path)         #* sys.path shows the file location
# print(dir(namedtuple))  #* dir() shows all the methods for that function
#!############################################ Result: nametuple from collections/sys.path/dir()

# from pathlib import Path

# path = Path("__init__.py/Test.py")

# print(path.exists())
# print(path.is_file())
# print(path.is_dir())
# print(path.name)
# print(path.stem)
# print(path.suffix)
# print(path.parent)
# x = path.with_suffix(".txt")
# print(x)

# print(path.absolute())
# # path.mkdir()
# # path.rmdir()
# # path.rename("ecommerce2")
# # path1 = [p for p in path.iterdir() if p.is_dir()]
# # path2 = [p for p in path.glob("*.py")]
# # py_files = [p for p in path.rglob("*.py")]
#!############################################ Result: Path

# from pathlib import Path
# from time import ctime

# path = Path("__init__.py/Test.py")

# print(path.exists())
# path.rename("New_folder/test.py")
# path.unlink()

# print(ctime(path.stat().st_atime))  #* for showing the time of the code

# print(path.read_text())
# print(path.read_bytes())
# print(path.write_text("Hello"))
# print(path.write_bytes())
#!############################################ Result: more path

# from pathlib import Path


# source = Path("__init__.py/Test.py")
# target = Path() / "__init__.py"

# # target.write_text(source.read_text())

# * or:

# from pathlib import Path
# import shutil

# source = Path("__init__.py/Test.py")
# target = Path("__init__.py/app.py")

# shutil.copy(source, target)
#!############################################ Result: copying files

# from pathlib import Path
# from zipfile import ZipFile

# with ZipFile("file.zip", "w") as file:  #* how to create zip file
#     for path in Path("__init__.py").rglob("*.*"):
#         file.write(path)

# with ZipFile("file.zip") as file2:  #* how to read zip file
# print(file2.namelist())
# info = file2.getinfo("__init__.py/app.py")
# print(info.file_size)
# print(info.compress_size)
# print(info)

# file2.extractall("Arvinam")  #* how to extract
#!############################################ Result: file.zip

# import csv

# with open("data.csv", "w") as file:   #* how to write CSV
#     writer = csv.writer(file)
#     writer.writerow(["transaction_id", "product_id", "price"])
#     writer.writerow([1000, 1, 5])
#     writer.writerow([1001, 2, 15])


# with open("dara.csv") as file:   #* how to read CSV
#     reader = csv.reader(file)
#     print(list(reader))
#     for row in reader:
#         print(row)
#!############################################ Result: file.csv

# import json
# from pathlib import Path

# # movies = [
# #     {"id": 1, "title": "gladiator", "year": 2000},
# #     {"id": 2, "title": "terminator", "year": 1989},
# #     {"id": 3, "title": "castaway", "year": 2000}
# # ]

# # data = json.dumps(movies)
# # Path("movies.json").write_text(data)   #* how to write json

# data = Path("movies.json").read_text()   #* how to read json
# movies = json.loads(data)
# print(movies)
#!############################################ Result: file.json

# import xml.etree.ElementTree as ET


# tree = ET.parse("books.xml")
# root = tree.getroot()

# * for reading an xml file:
# for book in root.findall("book"):
#     title = book.find("title").text
#     author = book.find("author").text
#     year = book.find("year").text
#     print(f"Title: {title}, Author: {author}, Year: {year}")

# * for editing or changing an xml file:
# first_book = root.find("book")
# first_book.find("year").text = "1926"

# tree.write("books.xml")
# print("xml file modified")

# * for adding new elements to xml:
# new_book = ET.Element("book")
# ET.SubElement(new_book, "title").text = "12 rules for life"
# ET.SubElement(new_book, "author").text = "jordan peterson"
# ET.SubElement(new_book, "year").text = "2020"

# root.append(new_book)
# tree.write("books.xml")
# print("done!!")

# * for removeing an element in an xml file:
# for book in root.findall("book"):
#     if book.find("year").text == "2020":
#         root.remove(book)

# tree.write("books.xml")
# print("done!!!")

# * makeing a new xml file:
# root = ET.Element("store")

# product1 = ET.SubElement(root, "product1", id="1001")
# ET.SubElement(product1, "name").text = "Ipad pro"
# ET.SubElement(product1, "price").text = "500"

# product2 = ET.SubElement(root, "product2", id="1002")
# ET.SubElement(product2, "name").text = "Bits"
# ET.SubElement(product2, "prcie").text = "1100"

# tree = ET.ElementTree(root)
# tree.write("store.xml", encoding="UTF-8", xml_declaration=True)
# print("done!!!!")
#!############################################ Result: file.xml

# import sqlite3
# import json
# from pathlib import Path

# * creating a sqlite file:
# movies = json.loads(Path("movies.json").read_text())

# with sqlite3.connect("db.sqlite3") as conn:
#     command = "INSERT INTO Movies VALUES(?,?,?,?)"
#     for movie in movies:
#         conn.execute(command, tuple(movie.values()))
#     conn.commit()

# * reading from a sqlite file:
# with sqlite3.connect("db.sqlite3") as conn:
#     command = "SELECT * FROM Movies"
#     cursor = conn.execute(command)
#     # for row in cursor:
#     #     print(row)
#     movies = cursor.fetchall()
#     print(movies)
#!############################################ Result: sqlite file

# import time


# def send_email():
#     for i in range(10):
#         pass


# start = time.time()
# send_email()
# end = time.time()

# print(end - start)
#!############################################ Result: import time

# from datetime import datetime, timedelta
# import time

# dt = datetime(2021, 1, 20)
# dt = datetime.now()
# dt = datetime.strptime("2021/05/23", "%Y/%m/%d")
# dt = datetime.fromtimestamp(time.time())
# print(dt)
# print(f"{dt.year}--{dt.month}")
# print(dt.strftime("%Y/%m"))


# dt1 = datetime(2021, 1, 20)
# dt2 = datetime.fromtimestamp(time.time())
# duration = dt2 - dt1
# print(duration.total_seconds())

# dt3 = datetime.fromtimestamp(time.time()) + timedelta(days=10, seconds=500)
# print(dt3)
#!############################################ Result: import datetime

# import random
# import string

# print(random.random())
# print(random.randint(1, 10))
# print(random.choice([1, 2, 3, 4]))
# print(random.choices([1, 2, 3, 4], k=2))

# print("".join(random.choices("ahdafhua", k=4)))

# numbers = [1, 2, 3, 4]
# random.shuffle(numbers)
# print(numbers)

# print(string.ascii_letters)
# print(string.digits)

# # * random password:
# print("".join(random.choices(string.ascii_letters + string.digits, k=12)))
#!############################################ Result: import random
