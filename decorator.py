def decorator(func):
    def college():
        print("before  taking addmision we have to fill the form")
    
        func()
        print("after taking addmision we have to pay fees")
    return college
@decorator
def student():
    print("student is taking addmision")
student()