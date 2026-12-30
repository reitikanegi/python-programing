class Student:   # creating class
    name = "karan kumar"

s1 = Student() # object
print(s1.name)
s2 = Student()
print(s2.name)

class car:
    colour = "black"
    brand = "BMW"
car1 = car()
print(car1.colour)
print(car1.brand)

# __init__  Function 
class Student:
    def __init__(self):
        print(self)
        print("adding new student in database..")

s1 = Student()
print(s1)
# print(s1.name)
# s2 = Student()
# print(s2.name)

class Student:
    college_name = "Dr. A.P.J Abdul Kalam Institute of Technology"

    # default constructure
    # def __init__(self):
    #     pass

    # parameterized constructor
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        # print("adding new student in database")

    def welcome(self):
        print("welcome student", self.name)

    def get_marks(self):
        return self.marks

s1 = Student("karan", 90)
s1.welcome()
print(s1.get_marks())
# print(s1.name, s1.marks)#karan 90

# s2 = Student("arjun", 88)
# print(s2.name, s2.marks) # arjun 88

# create student class that takes name and marks of 3 subjects as arguments in constructor.
class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name, "your average score is:", sum / 3 )

s1 = student("tony stark", [99, 88, 93])
s1.get_avg()
s1.name = "ironman"
s1.get_avg()

# create Account class with 2 attributes - balance and account no
# create methods for debit, credit and printing the balance
class Account:
    def __init__(self, balance, account_num):
        self.balance = balance
        self.account_num = account_num
    
    #debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("Total balance: ", self.get_balance())

    #credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("Total balance: ", self.get_balance())

    def get_balance(self):
        return self.balance
 

acc1 = Account(10000, 101) 
acc1.debit(1000)
acc1.credit(15000)
acc1.credit(800)


# Password Validation Decorator
def check_password(fn):
    def wrapper(password):
        if password == "Python123":
            return fn(password)
        else:
            print("Incorrect password")
    return wrapper
        
@check_password
def access(password):
    print("Access granted")

access("Python123")
access("abc123")

