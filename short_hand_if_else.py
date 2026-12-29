a = 300
b = 3303
print("A") if a > b else print("=") if a == b else print("B") 

# odd or even
num = int(input("Enter the number: "))
print("Number is even") if num % 2 == 0 else print("Number is odd")

# Maximum of Two Numbers
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
maximum = a if a > b else b
print("maximum number is: ", maximum)

num = int(input("Enter the number:"))
result = num if num >= 0 else -num
print(result)

amount = float(input("Enter shopping amount: "))
final_amount = amount * 0.90 if amount >= 1000 else amount
print("Final Amount: ",final_amount)

year = int(input("Enter a year: "))
result = "Leap Year" if (year % 4 == 0 and year % 100 != 0) else "not leap year"
print(result)

number = int(input("enter the number: "))
result = "divisible by both" if (number % 3 == 0 and number % 5 == 0) else "not divisible by 3 and 8"
print(result)

text = input("Enter the string: ")
result = "Empty" if len(text) == 0 else "Not empty"
print(result)

user_name = input("Enter thr username: ")
result = "Welcome admin" if user_name == "admin" else "Welcome user."
print(result)

num = int(input("Enter the number: "))
print_ = "positive." if num > 0 else ("negative." if num < 0 else "zero.")
print(print_)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_odd = []
for i in number:
    result = "even" if i % 2 == 0 else "odd"
    even_odd.append(result)
print(even_odd)