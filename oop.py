class Player:
    def __init__(self, playerName, playerPosition):
        self.playerName = playerName
        self.playerPosition = playerPosition

    def printMe(self):
        print(self.playerName + " - " + self.playerPosition)

class NFLTeam:
    def __init__(self, teamName, players):
        self.teamName = teamName
        self.players = players

player1 = Player("Joe Montana", "QB")
player2 = Player("Barry Sanders", "RB")
player3 = Player("Jerry Rice", "WR")
player4 = Player("Graham Gano", "K")

playerList = [player1, player2, player3, player4]

teamName = input("Please enter the NFL team name:\n")
team = NFLTeam(teamName, playerList)
print("\nTeam Name: " + team.teamName)
print("Players: ")

for player in team.players:
    player.printMe()
