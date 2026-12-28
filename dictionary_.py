#  Create a dictionary containing your name, age, and city. Print each value.
student = { 'Name':'Ritika Negi', 'Age': 20, 'city': 'khatima'}
print(student)

# Create a dictionary of 5 students and their marks. Print the dictionary.
students = {'mohit': 98, 'Ritika':96, 'Poonam':89, 'Megha':66,'Anjali':78}
print(students)

# Print only the student's name.
student = {"name": "Ritika", "age": 20, "marks": 85}
print(student["name"])

# Add a new key "grade" to the dictionary.
student = { 'Name':'Ritika Negi', 'Age': 20, 'city': 'khatima'}
student['grade'] = 'A'
print(student)

# Change the "marks" value to 95.
student = {"name": "Ritika", "age": 20, "marks": 85}
student['marks'] = 95
print(student)

# Delete the "age" key from the dictionary.
student = {"name": "Ritika", "age": 20, "marks": 85}
del student['age']
print(student)

# Check whether "name" exists in the dictionary.
student = {"name": "Ritika", "age": 20, "marks": 85}
if "name" in student:
    print("name exists.")
else:
    print("not exists.")

# print all keys of a dictionary
student = {"name": "Ritika", "age": 20, "marks": 85}
print(student.keys())

# Print all values of a dictionary.
student = {"name": "Ritika", "age": 20, "marks": 85}
print(student.values())

# Print both keys and values using a for loop
student = {"name": "Ritika", "age": 20, "marks": 85}
for key in student:
    print(key, student[key])

# Create a dictionary of 5 products and their prices. Find the total price of all products.
product = {
    'pen': 20,
    'book': 100,
    'bag': 500,
    'bottle': 150,
    'pencil': 10
}
total = 0
for price in product.values():
    total = total + price
print(total)

# Find the student with the highest marks.
marks = {
    "Rahul": 85,
    "Aman": 72,
    "Priya": 91,
    "Neha": 68
}
highest = 0
highest_student = ""
for student, marks_value in marks.items():
    if marks_value > highest:
        highest = marks_value
        highest_student = student
print(highest_student,highest)

# Count the frequency of each character in:
frequency = {}
for char in "programmig":
    if char in frequency:
        frequency[char] = frequency[char] + 1
    else:
        frequency[char] = 1
print(frequency)

# Count how many times each number occurs in a list:
numbers = [1, 2, 2, 3, 1, 4, 2, 5, 4]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] = frequency[num] + 1
    else:
        frequency[num] = 1
print(frequency)

# Create a dictionary from two lists:
names = ["A", "B", "C"]
marks = [80, 90, 75]
student = {}
for name, marks in zip(names, marks):
    student[name] = marks
print(student)

# Given a dictionary, find the sum of all values.
marks = {
    "Rahul": 85,
    "Aman": 72,
    "Priya": 91,
    "Neha": 68
}
total = 0
for values in marks.values():
    total = total + values
print(total)
    
                #  OR
print(sum(marks.values()))

# Find the average of dictionary values.
marks = {
    "Rahul": 85,
    "Aman": 72,
    "Priya": 91,
    "Neha": 68
}
total = 0
for values in marks.values():
    total = total + values
average = total / len(marks)
print(average)

# Remove all items whose value is less than 75.
marks = {
    "Rahul": 85,
    "Aman": 72,
    "Priya": 91,
    "Neha": 68
}
remove = []
for student, values in marks.items():
    if values < 75:
        remove.append(student)
for student in remove:
    del marks[student]
print(marks)

# Find the number of key-value pairs in a dictionary without using len().
marks = {
    "Rahul": 85,
    "Aman": 72,
    "Priya": 91,
    "Neha": 68
}
total = 0
for i in marks:
    total = total + 1
print(total)

# Swap keys and values:
d = {"a": 1, "b": 2, "c": 3}
nd = {}
for char, num in d.items():
    nd[num] = char
print(nd)

# Find the second highest value in a dictionary.
marks = {
    "Rahul": 85,
    "Aman": 72,
    "Priya": 91,
    "Neha": 68
}
highest = 0
second_highest = 0
for num in marks.values():
    if num > highest:
        second_highest = highest
        highest = num
    elif num > second_highest:
        second_highest = num
print(second_highest)
                #    or
values = sorted(marks.values())
print(values[-2])

# Merge two dictionaries without using update().
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"d": 4, "e": 5, "f": 6}
dict_ = {}
for char, num in dict1.items():
    dict_[char] = num
for char, num in dict2.items():
    dict_[char] = num
print(dict_)

# Find the common keys between two dictionaries.
dict1 = {"a": 10, "b": 20, "c": 30, "d": 40}
dict2 = {"c": 50, "d": 60, "e": 70, "f": 80}
common = []
for key in dict1.keys():
    for k in dict2.keys():
        if key == k:
            common.append(key)
print(common)

# Find keys that exist in the first dictionary but NOT in the second.
dict1 = {"a": 10, "b": 20, "c": 30, "d": 40}
dict2 = {"c": 50, "d": 60, "e": 70, "f": 80}
one = []
for key in dict1.keys():
    if key not in dict2:
        one.append(key)
print(one)

# Create a dictionary containing numbers from 1 to 10 and their squares.
dict_ = {}
for i in range(1,11):
    key = i
    value = i * i
    dict_[key] = value
print(dict_)

# Create a dictionary containing numbers from 1 to 20 and classify each number as "even" or "odd".
dictionary = {}
for i in range(1,21):
    key = i
    if key % 2 == 0:
        value = "even"
    else:
        value = "odd"
    dictionary[key] = value
print(dictionary)

# Create a new dictionary containing only students who passed (marks >= 50).
students = {
    "Rahul": 85,
    "Aman": 45,
    "Priya": 92,
    "Neha": 38
}
passed = {}
p = []
for key, value in students.items():
    if value >= 50:
        passed[key] = value
print(passed)

# Find the word with the maximum length in a dictionary's keys.
words = {
    "cat": 1,
    "elephant": 2,
    "tiger": 3,
    "butterfly": 4
}
max_len = 0
word = ""
for key in words.keys():
    length = len(key)
    if length > max_len:
        max_len = length
        word = key
print(word)

# Count the frequency of each word using a dictionary.
sentence = "python is easy and python is powerful"
freq = {}
words = sentence.split()
for i in words:
    if i in freq:
        freq[i] = freq[i] + 1
    else:
        freq[i] = 1
print(freq)
     
# Create a nested dictionary for 3 students.
student = {
    "student1":{
        "name":"Ritika",
        "age": 20,
        "marks": 85
    },
    "student2":{
        "name":"Mohit",
        "age":19,
        "marks": 89
    },
    "student3":{
        "name":"Poonam",
        "age":20,
        "marks":84
    }
}
for key in student.keys():
   print(student[key]["marks"])     

# Find the student with the highest marks
students = {
    "Rahul": 85,
    "Aman": 92,
    "Priya": 78,
    "Neha": 95,
    "Mohit": 88
}
highest = 0
highest_student = ""
for key,value in students.items():
   if value > highest:
       highest = value
       highest_student = key
print(highest_student)


# Find the average marks of only the students who passed (marks >= 50).
students = {
    "Rahul": 85,
    "Aman": 45,
    "Priya": 92,
    "Neha": 38,
    "Mohit": 67
}
total = 0
count = 0
for marks in students.values():
    if marks >= 50:
        total = total + marks
        count = count + 1
average = total / count
print(average)

# Find the product with the lowest price and print its name.
products = {
    "laptop": 50000,
    "phone": 20000,
    "tablet": 15000,
    "headphones": 3000
}
lowest_price = float("inf")
product = ""
for key, value in products.items():
    if value < lowest_price:
        lowest_price = value
        product = key
print(product)

# Create a new dictionary where:
# marks ≥ 80 → "Excellent"
# marks ≥ 50 → "Pass"
# marks < 50 → "Fail"
marks = {
    "Rahul": 85,
    "Aman": 45,
    "Priya": 92,
    "Neha": 38,
    "Mohit": 67
}
new = {}
for key, mark in marks.items():
    if mark >= 80:
        new[key] = "excellent"
    elif mark >= 50:
        new[key] = "Pass"
    else:
        new[key] = "Fail"
print(new)

# Increase the price of every product by 10% and create a new dictionary.
prices = {
    "apple": 100,
    "banana": 40,
    "mango": 150,
    "orange": 80
}
new = {}
for key, price in prices.items():
    new[key] = prices[key] + (prices[key] * 10 / 100)
print(new)

# Create a new dictionary containing only the students who scored above the average marks.
students = {
    "Rahul": 85,
    "Aman": 45,
    "Priya": 92,
    "Neha": 38,
    "Mohit": 67
}
new = {}
total = 0
for marks in students.values():
    total = total + marks
average = total / len(students)
for key, marks in students.items():
    if marks > average:
       new[key] = marks
print(new)

# Create a new dictionary where duplicate values are removed.
d = {
    "a": 10,
    "b": 20,
    "c": 10,
    
    "d": 30,
    "e": 20
}
n = {}
for key, value in d.items():    
    if value in n.values():
        continue
    else:
        n[key] = value
print(n)

info = {
    'name': 'Karan',
    'age': 19,
    'eligible': True, 
    }
print(info)
print(info.keys())
print(info.values())
for key in info.keys():
    print(f"the value corresponding to the key {key} is {info[key]}")

info = {
    'name': 'Karan',
    'age': 19,
    'eligible': True, 
    }
print(info.items())
for key , value in info.items():
    print(f"the value corresponding to the key {key} is {value}")

ep1 = {122:24, 255:89, 567:69}
ep2 = {546:87, 746:97}
ep1.update(ep2) #update elememt of ep2 in ep2.
print(ep1)
ep1.pop(122) #pop a selected specific element.
print(ep1)
ep1.popitem() # popitem remove last items from the dictionary.
ep1.clear()# clear the ep1 dict elements
del ep2[546]
print(ep2)