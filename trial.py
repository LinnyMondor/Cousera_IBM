class sports(object):
    def __init__(self, team_name, no_players):
        self.team_name = team_name
        self.no_players = no_players
    def average_score(self, points):
        self.points = points
        sum = 0
        for i in points:
            sum += i
        try:
           average =round(sum/len(points), 2)
        except ZeroDivisionError:
            print("Key in the scores of the team")
        else:
            print(f"The average score of team {self.team_name} is {average}")

T1= sports('Atlanta', 13)
T1.average_score([45,14,45])

        

       