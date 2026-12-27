with open("input.txt", "r") as source, open("output.txt", "w") as destination:
    data = source.read()
    destination.write(data)