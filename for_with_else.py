# Check if a number is present
nums = [10, 20, 30, 40, 50]
for i in nums:
    if i == 30:
        print("found.")
        break
else:
    print('not found.')

# Search for a name
names = ["Rahul", "Aman", "Priya", "Neha"]
for i in names:
    if i == "Neha":
        print("found")
        break
else:
    print('not found.')

# Check whether a number is prime
num = int(input("enter the number: "))
if num < 2:
    print("Not a prime number.")
else:
    for i in range(2,num):
        if num % i == 0:
            prime = False
            print("not a prime number.")
            break
    else:
        print("prime number.")

# Find a number divisible by 7
nums = [12, 25, 31, 45, 35, 50]
for i in nums:
    if i % 7 == 0:
        print(i)
        break
else:
    print("no number divisible by 7.")

# Password search
passwords = ["abc123", "hello123", "python456", "admin123"]
user = input("Enter the password: ")
for search in passwords:
    if search == user:
        print("password match.")
        break
else:
    print("password not match.") 

# check if a list containing any neg number
nums = [5,8,30,3,9,10,-8]
for i in nums:
    if i < 0:
        print("negative number found")
        break
else:
    print("no negative number found.")

# find the first even number 
nums = [3,7,11,15,18,21]
for i in nums:
    if i %2 == 0:
        print("first even number is: ", i)
        break
else:
    print("no even number found")

# prime number between 1 to 50
for i in range(2,51):
    for j in range(2,i):
        if i%j == 0:
            break
    else:
        print(i)

# Check whether a number is perfect
num = int(input("Enter the number: "))
sum = 0
for i in range(1,num):
    if num%i == 0:
        sum += i

if sum == num:
    print("perfect number.")
else:
    print("not perfect.")

nums = [2, 4, 6, 8, 10]
for n in nums:
    if n == 8:
        print("found")
        break
else:
    print("not found")