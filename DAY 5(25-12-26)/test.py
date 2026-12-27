'''P3 – Execution Logger Decorator
Create a decorator named execution_logger.

Requirements:
1. Print "Function execution started" before calling the original function.
2. Execute the original function.
3. Print "Function execution completed" after execution.
4. Create a function named student_details() that prints student name and course.
5. Apply the decorator using @execution_logger.'''

def execution_logger(func):

    def wrapper(*args, **kwargs):
        print("Function execution started")

        func(*args, **kwargs)

        print("Function execution completed")

    return wrapper


@execution_logger
def student_details(name, course):
    print("Student name:", name)
    print("Course:", course)


student_details("Priya", "Python")

