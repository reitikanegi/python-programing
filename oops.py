class Student:   # creating class
    name = "karan kumar"

s1 = Student() # object
print(s1.name)
s2 = Student()
print(s2.name)

class Car:
    colour = "black"
    name = "BMW"
car1 = Car()
print(car1.colour)
print(car1.name)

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
    college_brand = "Dr. A.P.J Abdul Kalam Institute of Technology"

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


class student:
    def __init__(self, name):
        self.name = name

s1 = student("Ritika")
print(s1.name)
del s1.name     # del Keyword: delete the object properties or object itself
print(s1.name)


# private attribute and methods: used within the class and are not accesible from outside the class
class account:
    def __init__(self, acc_no, acc_pass): # constructor method
        self.acc_no = acc_no
        self.__acc_pass = acc_pass # private attribute
    def reset_pass(self):  # public method
        print(self.__acc_pass)

acc1 = account("73648", "rti@ika")
print(acc1.acc_no)
print(acc1.__acc_pass) # it will through error as is is try to accesing the private attributes.
print(acc1.reset_pass())


class person:
    __brand = "anonymous" # private attribute
    def __hello(self): # private method
        print("hello person!")
    def welcome(self):
        self.__hello()
p1 = person()
print(p1.welcome())
# print(p1.__hello())
# print(p1.__brand)



# INHERITANCE:  One class(child/derived) inherit the properties or methods of other class(parent/base)
# SINGLE INHERITANCE
class Car:
    color = "black"
    @staticmethod # decorator (static method dont use the self parameters (work at class level.))
    def start():
        print("Car started...")

    @staticmethod
    def stop():
        print("Car stopped.")

class ToyotaCar(Car):
    def __init__(self, name):
        self.name = name
car1 = ToyotaCar("fortuner")
car2 = ToyotaCar("prius")
print(car1.name)
print(car1.start())
print(car1.color)

# MULTI-LEVEL INHERITANCE
class Car:
    color = "black"
    @staticmethod # decorator (static method dont use the self parameters (work at class level.))
    def start():
        print("Car started...")

    @staticmethod
    def stop():
        print("Car stopped.")

class ToyotaCar(Car):
    def __init__(self, name):
        self.name = name

class Fortuner(ToyotaCar):
    def __init__(self, type):
        self.type = type

car1 = Fortuner("diesel")
car1.start()


#  MULTIPLE INHERITNACE 
class A:
    varA = "welcome to class A"

class B:
    varB = "welcome to class B"

class C(A, B):
    varC = "welcome to class C"

c1 = C()
print(c1.varC)
print(c1.varB)
print(c1.varA)

# SUPER METHOD : super() method is used to access methods of the parents class.
class Car:
    def __init__(self, type):
        self.type = type
    @staticmethod # decorator (static method dont use the self parameters (work at class level.))
    def start():
        print("Car started...")

    @staticmethod
    def stop():
        print("Car stopped.")

class ToyotaCar(Car):
    def __init__(self, name, type):
        super().__init__(type)
        self.name = name
        super().start()

car1 = ToyotaCar("pruis", "electric")
print(car1.type)