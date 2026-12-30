# Decorator
def greet(fx):
    def mfx():
        print("Good morning.")
        fx()
        print("Have a nice day...")
    return mfx
@greet
def hello():
    print("hello Users!!")
hello()


def decorator(func):
    def modified_func():
        print("Function started.")
        func()
        print("Function ended.")
    return modified_func

@decorator
def study():
    print("I am learning python.")

study()


def repeat(func):
    def modified_func():
        print("hello")
        func()
    return modified_func

@repeat
def greet():
    print("hello")

greet()


# double result decorator
def double(func):
    def modified_func():
        result = func()
        return result * 2

    return modified_func

@double 
def number():
    return 10
print(number())


# square_result decorator
def square(func):
    def modified_func(*args, **kwargs):
        result = func(*args, **kwargs)
        return result ** 2
    return modified_func

@square
def add(a,b):
    return a + b

print(add(2,3))


def poaitive_only(fn):
    def mfn(n):
        if n > 0:
            fn(n)
        else:
            print("Invalid number")
    return mfn

@poaitive_only
def display(n):
    print(n)

display(10)
display(-5)


# Execution Timer
import time
import functools
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            end = time.perf_counter()
            elapsed_ms = (end - start)*1000
            print(f"{func.__name__} took {elapsed_ms:.4f}ms")
    return wrapper

@timer
def slow_add(a, b, delay=0.1):
    time.sleep(delay)
    return a + b
result = slow_add(3, 5, delay=0.2)
print(f"Result: {result}")


# call counter
def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0

    return wrapper

@count_calls
def greet(name):
    return f"hello, {name}!"
print(greet("meow meow😺"))
print(greet("bhaw bhaw🦮"))
print(greet("feuu feuu😗"))
print(f"Total calls: {greet.calls}")


# Logging
def login_required(func):
    def wrapper(is_logged_in):
        if is_logged_in:
            return func(is_logged_in)
        else:
            print(" Please login first")
    return wrapper

@login_required
def dashboard(is_logged_in):
    print("welcome to dashboard.🥰")
dashboard(True)
dashboard(False)


# Even number checker
def even_only(func):
    def m_func(n):
        if n % 2 == 0:
            return func(n)
        else:
            print("Odd numbers are not allowed.")
    return m_func

@even_only
def number(n):
    print(n)

number(10)
number(7)


# division safety decorator
def safe_division(fn):
    def wrapper(a, b):
        if (b != 0):
            return fn(a, b)
        else:
            print("cannot divided by Zero.")
    return wrapper

@safe_division
def divide(a, b):
    return a / b

print(divide(10, 2))
print(divide(10, 0))


# uppercase decorators 
def uppercase(fn):
    def wrapper():
        result = fn()
        return  result.upper()
    return wrapper

@uppercase
def greet():
    return "hello python"

print(greet())


# Universal Decorator
def execute(fn):
    def wrapper(*args, **kwargs):
        print("function started.")
        result = fn(*args, **kwargs)
        print("function ended")
        return result
    return wrapper

@execute
def add(a, b):
    return a + b

@execute
def multiply(a, b, c):
    return a * b * c

print(add(2, 3))
print(multiply(2, 3, 4))


# functioncount call counter
def counter(fn):
    count = 0
    def wrapper():
        nonlocal count
        count += 1
        print(f"function called {count} times.")
        fn()
    return wrapper
@counter
def greet():
    print("Hello")
greet()
greet()
greet()


# Execution Time Calculator
import time
def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("Execution time:", end - start)
    return wrapper

@timer
def calculate():
    for i in range(1000000):
        pass
    print("Completed")
calculate()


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
