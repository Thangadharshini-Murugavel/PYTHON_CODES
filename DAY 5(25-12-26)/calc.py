def calculator_logger(func):

    def wrapper(*args, **kwargs):
        print("Function execution started")

        res = func(*args, **kwargs)
        print("Function execution completed")
        return res

        

    return wrapper

@calculator_logger
def add(a, b):
    return a + b

print("Result: ",add(5,7))

