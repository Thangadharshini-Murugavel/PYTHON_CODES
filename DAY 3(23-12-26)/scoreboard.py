class Scoreboard:

    def __init__(self, score):
        self.__score = score

    def set_score(self, score):
        if score >= 0 and score <= 100:
            self.__score = score
        else:
            print("Invalid Input")

    def get_score(self):
        return "Score : " + str(self.__score)


s1 = Scoreboard(-3)

s1.set_score(-3)

print(s1.get_score())