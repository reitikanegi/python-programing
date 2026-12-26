# reading a file 
f = open("demo.txt", "r")

# data = f.read()   # reads entire file
# print(data)
# print(type(data))

line = f.read(5)
print(line)

line1 = f.readline()   # read one line at a time
print(line1)
f.close()

# writing a file.
f = open("demo.txt", "w")
data = f.write("this is a new line")  #overwrite the entire file
print(data)
# f = open("demo.txt", "a")
append1 = f.write("\nthis is a next line")  #write at the end
print(append1)
f.close()

f = open("demo.txt",'r+')
f.write("abc")
print(f.read())
f.close()

# WITH SYNTAX
with open("demo.txt", "r") as f:
    data = f.read()
    print(data)

with open("demo.txt", "w") as f:
    f.write("new data")

#  deleting a file
import os
os.remove("demo.txt")


with open("practice.txt", "r") as f:
    data = f.read()

new_data = data.replace("Java", "Python")
print(new_data)

with open("practice.txt", "w") as f:
    f.write(new_data)

def check_for_words():
    word = "learning"
    with open("practice.txt", "r") as f:
        data = f.read()
    if(data.find(word) != -1):
        print("found")
    else:
        print("not found")

check_for_words()