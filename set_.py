s = {3,4,5,6,7}
print(s)

# Create a set of 5 fruits and print each element using a loop.
fruits = {"apple", "mango", "litchi", "watermelon", "grapes"}
for i in fruits:
    print(i)

#    Add an element to a set using add(). 
fruits = {"apple", "mango", "litchi", "watermelon", "grapes"}
fruits.add("gawava")
print(fruits)

# Add multiple elements to a set using update().
number = {1,2,3}
number.update([4,5,6])
print(number)

# Remove an element from a set using remove().
fruits = {"apple", "mango", "litchi", "watermelon", "grapes"}
fruits.remove("mango")
print(fruits)

# Remove an element using discard() and observe the difference from remove().
fruits = {"apple", "mango", "litchi", "watermelon", "grapes"}
fruits.discard("gawava")
print(fruits)

# Find the length of a set using len().
fruits = {"apple", "mango", "litchi", "watermelon", "grapes"}
print(len(fruits))

# Check whether a particular element exists in a set using in
fruits = {"apple", "mango", "litchi", "watermelon", "grapes"}
if "mango" in fruits:
    print("element present in set.")
else:
    print("element not present.")

# Create a set from a list.
fruits = ["apple", "mango", "litchi", "watermelon", "grapes"]
print(set(fruits))

# Remove duplicate elements from a list using a set.
num = [1,2,3,4,2,5,4,3,6,7]
print(set(num))

# Find the union of two sets.
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1.union(set2))

# Find the intersection of two sets.
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1.intersection(set2))

# Find the difference between two sets.
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1.difference(set2))
print(set2.difference(set1))

# Find the symmetric difference between two sets.
set1 = {1,2,3,4}
set2 = {3,4,5,6}
print(set1.symmetric_difference(set2))

# Check whether two sets are equal.
set1 = {1,2,3,4}
set2 = {1,2,3,4}
if set1 == set2:
    print("both set are equal.")
else:
    print("both are different.")

# Check whether one set is a subset of another.
set1 = {3,4}
set2 = {3,4,5,6}
if set1.issubset(set2):
    print("set1 is a subset of set2.")
else:
    print("set1 is not a subset of set2.")

# Check whether one set is a superset of another.
set1 = {3,4}
set2 = {3,4,5,6}
if set2.issuperset(set1):
    print("set1 is super set of set2.")
else:
    print("set1 is not a superset of set2.")

# Check whether two sets are disjoint.
set1 = {3,4}
set2 = {5,6}
if set1.isdisjoint(set2):
    print("yes is disjoint")
else:
    print("not disjoint")

# Given two sets of student names, find students who are present in both sets.
student1 = {"reitika","mohit","poonam","diya"}
student2 = {"reitika","mohit","sonu","monu"}
print(student1.intersection(student2))

# Given two sets:
# Find:
# 1.Union
# 2.Intersection
# 3.Difference A - B
# 4.Difference B - A
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(B.difference(A))

# Given three sets, find elements common to all three
set1 = {1, 2, 3, 4, 5}
set2 = {2, 3, 4, 6}
set3 = {3, 4, 7, 8}
result = set1.intersection(set2,set3)
print(result)

# Find numbers that occur more than once in a list
numbers = [1, 2, 3, 2, 4, 5, 3, 6, 2]
seen = set()
duplicate = set()
for num in numbers:
    if num in seen:
        duplicate.add(num)
    else:
        seen.add(num)
print(duplicate)

# Check whether all elements of one list are present in another list
list1 = [1, 2, 3]
list2 = [1, 2, 3, 4, 5]
set1 = set(list1)
set2 = set(list2)
if set1.issubset(set2):
    print("all elements are present. ")
else:
    print("all elements are not present.")

# Given two lists, find common elements without duplicates
list1 = [1, 2, 2, 3, 4, 5]
list2 = [3, 4, 4, 5, 6, 7]
set1 = set(list1)
set2 = set(list2)
result = set1.intersection(set2)
print(result)

