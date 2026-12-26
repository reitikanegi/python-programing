num = int(input("enter the number: "))
if num > 0:
    print('number is postive.')
elif num < 0:
    print('number is negative.')
else:
    print('number is zero.')

num1 = int(input('Enter the first number: '))
num2 = int(input('Enter the second number: '))
if num1 > num2:
    print('largest number:', num1)
else:
    print('largest number:',num2)

num = int(input("enter the number: "))
if num % 2 == 0:
    print('numnber is even.')
else:
    print('number is odd')

for i in range(1,101):
    print(i)

num = int(input('enter the number: '))
for i in range(1,11):
    print(num,"X",i,"=",num*i)

n = int(input('enter the number:'))
sum = 0
for i in range(1,n-1):
    sum = sum + i 
    print(sum)

n = int(input("enter the number: "))
count = 0
while n > 0:
    n = n // 10
    count = count + 1
print(count)

a = "hello"
b = "world"
print(a+" "+b)

unit = int(input("enter units: "))
if unit <= 100:
    cost = unit * 5
    print("Total bill: ",cost)
elif unit <= 200:
    cost = (100*5) + ((unit - 100)*7)
    print("Total bill: ", cost)
elif unit > 200:
    cost = (100*5) + ((100 * 7)) + ((unit - 200) * 10)
    print("Total bill: ", cost)

print("---------STUDENT RESULT----------")
computer = int(input('COMPUTER: '))
os = int(input('OS: '))
ml = int(input('MACHINE LEARNING: '))
ai = int(input('ARTIFICIAL INTELIGENCE: '))
dsa = int(input('DATA STRUCTURE: '))
total = computer + os + ml + ai + dsa
print('SUM: ',total)
percentage = sum * 100 / 500
print('PERCENTAGE: ',percentage)
if percentage >= 90:
    print("GRADE: A")
elif percentage >= 75:
     print("GRADE: B")
elif percentage >= 60:
     print("GRADE: C")   
elif percentage >= 40:
     print("GRADE: D")
else:
     print("GRADE: Fail")

balance = 500000
amount = int(input("enter the amount you want to withdrwal: "))
if amount <= 0:
    print("Invalid amount.")
elif amount > balance:
    print("insufficient balance!")
else:
    balance = balance - amount
    print("withdraw",amount, "successfully!..Remaining balance: ",balance)

customers = ["Aman", "Riya", "Neha", "Aman", "Riya", "Karan"]
seen = []
duplicate = []
for i in customers:
    if i in seen:
        duplicate.append(i)
    else:
        seen.append(i)
print(duplicate)

salary = [35000, 50000, 42000, 75000, 60000, 45000]
highest_salary = salary[0]
lowest_salary = salary[0]
total = 0
count = 0
for i in salary:
    if i > highest_salary:
        highest_salary = i
    if i < lowest_salary:
        lowest_salary = i
    total = total + i
    if i > 50000:
        count = count + 1
average = total / len(salary)
print("Highest salary: ", highest_salary)
print("Lowest aalary: ", lowest_salary)
print("average salary: ", average)
print("count: ", count) 

prices = [250, 100, 450, 300, 150]
total = 0
for i in prices:
    total = total + i
if total > 1000:
    discount = total * 10 / 100
    final_amount = total - discount
else:
    final_amount = total
print("Total Amount: ", total)
print("Final Amount",final_amount)

marks = [45, 78, 92, 33, 67, 88, 29, 74, 56, 95]
highest = marks[0]
lowest = marks[0]
total = 0
count1 = 0
count2 = 0
for i in marks:
    if i > highest:
        highest = i
    if i < lowest:
        lowest = i
    total = total + i
    if i >= 40:
        count1 = count1 + 1
    if i > 80:
        count2 = count2 + 1
average = total / len(marks)
print("Highest marks: ",highest)
print("lowest marks: ",lowest)
print("Average marks: ",average)
print("number of students who passes (>= 40): ",count1)
print("Number of students who scored above 80: ", count2)

temperature = [32, 35, 31, 29, 38, 40, 36]
maximum = temperature[0]
minimum = temperature[0]
total = 0
count = 0
for i in temperature:
    if i > maximum:
        maximum = i
    if i < minimum:
        minimum = i
    if i > 35:
        count = count + 1
    total = total + i
average = total / len(temperature)
print("Maximum temperature: ", maximum)
print("Minimum temperature: ",minimum)
print("Average temperature: ",average)
print("Number of days with temperature above 35°C: ", count)

sales = [1200, 2500, 1800, 3200, 1500, 4000, 2800]
total = 0
highest = sales[0]
count1 = 0
count2 = 0
for i in sales:
    total = total + i
    if i > highest:
        highest = i 
    if i > 2000:
        count1 += 1
average = total / len(sales)
for i in sales:
    if i < average:
        count2 += 1
print("Total sales: ", total)
print("Highest sales: ",highest)
print("Average sales: ",average)
print("Number of days where sales were above ₹2,000: ", count1)
print("Bonus: Number of days where sales were below the average: ",count2)

age = [20, 21, 22, None, 24, None, 26]
ages = []
total = 0
count = 0
for i in age:
    if i is not None:
        total = total + i
        count = count + 1
average = total / count
for i in age:
    if i is None:
        i = average
        ages.append(i)
    else:
        ages.append(i)
print("Average age: ",average)
print("updated ages: ", ages)

actual =    [1, 1, 0, 1, 0, 1]
predicted = [1, 0, 0, 1, 1, 1]
correct = 0
incorrect = 0
for i in range(len(actual)):
    if actual[i] == predicted[i]:
       correct += 1
    else:
        incorrect += 1
accuracy = correct / len(predicted) * 100
print("Correct prediction:" ,correct)
print("incorrect prediction:", incorrect)
print("Accuracy:", accuracy)

ages = [22, 38, None, 35, 28, None, 40, 19, None, 31]
updated_age = []
total = 0
count = 0
count1 = 0
for i in ages:
    if i is not None:
       total = total + i
       count = count + 1
average = total / count
for i in ages:
    if i is None:
        i = average
        updated_age.append(i)
        count1 = count1 + 1
    else:
        updated_age.append(i)
print("Average ages: ", average)
print("Missing ages: ",count1)
print("Cleaned ages: ",updated_age)

customers = [
    {"name": "Aman", "age": 21, "city": "Delhi"},
    {"name": "Riya", "age": None, "city": "Mumbai"},
    {"name": "Neha", "age": 24, "city": None},
    {"name": "Karan", "age": 22, "city": "Delhi"}
]
cleaned_customer = []
count1 = 0
count2 = 0
count = 0
total = 0
for i in customers:
    if i["age"] is None:
        count1 += 1
    if i["city"] is None:
        count2 += 1
        i["city"] = "unknown"
    if i["age"] is not None:
        total = total + i["age"]
        count += 1
average = total / count
for i in customers:
    if i["age"] is None:
        i["age"] = average
        cleaned_customer.append(i)
    else:
        cleaned_customer.append(i)
print("number of customer having missing age: ",count1)
print("number of customer having missing city: ",count2)
print("cleaned customer data: ",cleaned_customer)
        
customers = [
    {"name": "Aman", "age": 21, "city": "Delhi"},
    {"name": "Riya", "age": 22, "city": "Mumbai"},
    {"name": "Aman", "age": 21, "city": "Delhi"},
    {"name": "Neha", "age": 24, "city": "Dehradun"},
    {"name": "Riya", "age": 22, "city": "Mumbai"}
]
seen = []
duplicate = []
count = 0
for i in customers:
    if i in seen:
        count = count + 1
        duplicate.append(i)
    else:
        seen.append(i)
print("duplicate customer records: ",duplicate)
print("number of duplicate: ",count)

sales = [
    {"product": "Laptop", "price": 50000, "quantity": 2},
    {"product": "Mouse", "price": 500, "quantity": 5},
    {"product": "Laptop", "price": 50000, "quantity": 1},
    {"product": "Keyboard", "price": 1500, "quantity": 3},
    {"product": "Mouse", "price": 500, "quantity": 2}
]
total = 0
total_revenue = 0
highest_revenue = 0
highest_revenue_product = ""
for i in sales:
    revenue = i["price"] *i["quantity"]
    print("Total revenue of",i["product"],"=",revenue)
    total_revenue = total_revenue + revenue
    total = total + i["quantity"]
    if highest_revenue < revenue:
        highest_revenue = revenue
        highest_revenue_product = i["product"]
print("Total Revenue: ",total_revenue)
print("Total quantity: ",total)
print("Highest single_sale Revenue: ",highest_revenue)
print("highest revenue product: ",highest_revenue_product)

employees = [
    {"name": "Aman", "salary": 45000, "department": "IT"},
    {"name": "Riya", "salary": 60000, "department": "HR"},
    {"name": "Neha", "salary": 75000, "department": "IT"},
    {"name": "Karan", "salary": 50000, "department": "Finance"},
    {"name": "Priya", "salary": 80000, "department": "IT"}
]
highest_salary = 0
highest_employee = ""
lowest_salary = employees[0]["salary"]
lowest_employee = employees[0]["name"]
total = 0
count = 0
count1 = 0
for i in employees:
    if i["salary"] > highest_salary:
        highest_salary = i["salary"]
        highest_employee = i["name"]
    if i["salary"] < lowest_salary:
        lowest_salary = i["salary"]
        lowest_employee = i["name"]
    if i["salary"] > 50000:
        count1 += 1
    total = total + i["salary"]
    count += 1
average = total / count
print("Average salary: ",average)
print("Number of employees earning more than ₹50,000: ", count1)
print("highest paid salary: ",highest_salary)   
print("highest paid employee: ",highest_employee)
print("Lowest paid salary: ",lowest_salary)
print("Lowest paid employee: ",lowest_employee)
        
    
