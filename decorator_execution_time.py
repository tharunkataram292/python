import time
def decorator(func):
    def wrapper():
        print("before calling the function")
        start_time = time.time()
        func()
        end_time = time.time()
        print(f"Function executed in {end_time - start_time} seconds")
    return wrapper
@decorator 
def add():
    a=10
    b=20
    print(a+b)
add()