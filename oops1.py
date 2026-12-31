# class method
# we are trying to change class attributes
class person:
    name = "anonymous" #class attribute

    def change_name(self, name):
        self.name = name #instance attributes(  this will change instance attribute but it doesnn't change class attributes)
p1 = person()
p1.change_name("ritika negi")
print(p1.name) # o/p: ritika negi
print(person.name) # o/p: anonymous (class atributes doesn't change)

# TO CHANGE THE CLASS ATTRIBUTE
class person:
    name = "anonymous" 

    def change_name(self, name):
        person.name = name 
p1 = person()
p1.change_name("ritika negi")
print(p1.name) # o/p: ritika negi
print(person.name) # o/p: ritika negi

    #OR
class person:
    name = "anonymous" 

    def change_name(self, name):
        self.__class__.name = name # self.__class_.attribute_name
p1 = person()
p1.change_name("ritika negi")
print(p1.name) # o/p: ritika negi
print(person.name) # o/p: ritika negi

    # OR
class person:
    name = "anonymous" 
    @classmethod
    def change_name(cls, name):
        cls.name = name 
p1 = person()
p1.change_name("ritika negi")
print(p1.name) # o/p: ritika negi
print(person.name) # o/p: ritika negi

# PROPERTY DECORATOR

# without using property decorator 
class student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

    def calc_percentage(self):
        self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

stud = student(98, 97, 99)
print(stud.percentage)    
stud.phy = 76
print(stud.phy)
stud.calc_percentage()
print(stud.percentage)

# by using property decorator
class student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"

stud = student(98, 97, 99)
print(stud.percentage)    
stud.phy = 76
print(stud.phy)
print(stud.percentage)


# POLYMORPHISM: operator overloading
# when the same operator is allowed to have different meaning according to the context

# OPERATOR AND DUNDER FUNCTION
# a+b (addition)  a.__add__(b)
# a-b (subtraction) a.__sub__.(b)
# a*b (multiplication) a.__mul__.(b)
# a/b (division) a.__truediv__.(b)
# a%b (modulus) a.__mod__.(b)

print(1+2) #addition
print("ritka"+"negi") #concatination 
print([1, 2, 3] + [4, 5, 6]) #merge

# addition of complex number
class complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def show_number(self):
        print(self.real, "i +", self.img, "j")

    def __add__(self, num2):
        new_real = self.real + num2.real
        new_img = self.img + num2.img
        return complex(new_real, new_img)

num1 = complex(1, 3)
num1.show_number()

num2 = complex(4, 5)
num2.show_number()

num3 = num1 + num2
num3.show_number()


# define a circle class tp create a cirle with radius using the construtor
# Define an area() method of the class which calculates the area of the circle.
# Define a perimeter of the class whic allows you to calculates the perimeter of the circle.

class circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return (22/7) * self.radius ** 2

    def parameter(self):
        return 2 * (22/7) * self.radius

c1 = circle(21)
print(c1.area())
print(c1.parameter())

        