def fence(func):
    def wrapper():
        print("Entering the function...")
        func()
        print("Exiting the function...")
    return wrapper

@fence
def hello():
    print("Hello, World!")

@fence
def another_hello_function():
    print("Hello again!")

hello()
print("---")
another_hello_function()
# another_hello = fence(hello)
# another_hello()