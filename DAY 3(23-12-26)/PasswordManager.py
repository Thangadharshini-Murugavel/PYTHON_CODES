class User:
    def __init__(self):
       self.__password = "python12"

    def set_password(self,password):
        if isinstance(password,(str)) and len(password)==8 and password != "":
            self.__password = password 
            return "Password Updated Successful"
        return "invalid password"

    def check_password(self,password):
        if self.__password == password:
            return "Correct Passkey"
        else:
            return "Wrong Passkey"

u1 = User()

print(u1.check_password("python12"))

print(u1.set_password("java4567"))

print(u1.check_password("python12"))
print(u1.check_password("java4567"))

print(u1.set_password("abc"))

    