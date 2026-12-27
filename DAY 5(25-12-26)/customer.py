'''P6 – Custom File Context Manager
Create a custom class named FileManager.

Requirements:
1. Constructor accepts a filename and mode.
2. Implement __enter__() to open the file.
3. Return the file object from __enter__().
4. Implement __exit__() to close the file.
5. Use the class with a with statement.
6. Write and read some text using your context manager.'''

class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        print("File opened")
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
        print("File closed")


with FileManager("demo.txt", "w") as file:
    file.write("Learning Python Context Managers!")

print("Program completed")