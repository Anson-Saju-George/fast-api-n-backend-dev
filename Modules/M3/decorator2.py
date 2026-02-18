def custom_fence(fence_str: str = "+"):
    def decorator(func):
        def wrapper():
            if "/shipment" in fence_str:
                print("🚚 Shipment endpoint accessed! 🚚")
            else:
                print(fence_str * 10)
            func()
            if "/shipment" in fence_str:
                print("🚚 Shipment endpoint accessed! 🚚")
            else:
                print(fence_str * 10)
        return wrapper
    return decorator

@custom_fence("=====")
def hello():
    print("Hello, World!")

@custom_fence("-----")
def another_hello_function():
    print("Hello again!")

@custom_fence("/shipment")
def another_hello_function_decorator():
    print("Hello again!")

hello()
print("---")
another_hello_function()
print("---")
another_hello_function_decorator()