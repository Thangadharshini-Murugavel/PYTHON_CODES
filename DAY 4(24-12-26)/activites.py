'''P4 – Activity Logger
Now a slightly different challenge.

Create a program that:
1. Asks the user to enter today's activity.
2. Stores it in activity.txt.
3. Uses append mode ("a") so old activities are not deleted.
4. Reads the entire file.
5. Displays all previously stored activities.'''

f = open("activity.txt","a")
act = input("Enter any activity: ")

f.write(f"{act}\n")
f.close()

f = open("activity.txt", "r")

data = f.read()
print(data)

f.close()

