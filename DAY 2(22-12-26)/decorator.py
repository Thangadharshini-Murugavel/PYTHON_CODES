def message_decorator(g):
    def inner():
        print("Function is starting")

        result = g()
        print(result.upper())

        print("Function executed successfully")
    return inner

@message_decorator
def greet():
    return "greetings"


greet()
