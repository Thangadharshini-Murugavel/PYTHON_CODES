'''Create a custom exception called InvalidAgeError.

Requirements:
1. Get age from the user.
2. If age is below 18, raise InvalidAgeError.
3. Otherwise, print "Eligible to vote".
4. Handle your custom exception using except.'''

class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter your age: "))
    result = "Eligible to vote"

    if age<18:
        raise InvalidAgeError
    else:
        print(result)


except InvalidAgeError:
    print("Not Eligible to vote")





    