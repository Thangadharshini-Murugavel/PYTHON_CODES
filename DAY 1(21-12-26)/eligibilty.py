age = "21"
age = int(age)
experience = "2"
experience = int(experience)
salary = "25000.75"
salary = float(salary)
is_certified = "True"
if is_certified == "True":
    is_certified = True
else:
    is_certified = False


if age >= 21 and experience >= 2 and is_certified == True:
    print("eligible and certified")

