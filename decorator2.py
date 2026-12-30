# Limit Function Calls
def limit_calls(fn):
    count = 0
    def wrapper():
        nonlocal count
        if count < 3:
            count += 1
            return fn()
        else:
            print(" Call limit exceeded")
    return wrapper

@limit_calls
def greet():
    print("Hello")

greet()
greet()
greet()
greet()
greet()