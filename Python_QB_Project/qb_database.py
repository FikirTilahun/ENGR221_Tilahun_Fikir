import csv 
from Quarterback import Quarterback
class QBDatabase:
    def __init__(self):
        self.quarterbacks = {} # Dictionary to store quarterbacks with their names as keys

    def add_qb(self, quarterback): # insertion 
        self.quarterbacks[quarterback.name.lower()] = quarterback

    def delete_qb(self, name): # deletion
        if name in self.quarterbacks:
            del self.quarterbacks[name.lower()]

    def find_qb(self, name): # retrieval/searching
        return self.quarterbacks.get(name.lower(), None)
    
    def display_all_qbs(self): # traversal
        for name in self.quarterbacks:
            print(name)

    def load_data(self, filename): # loads data from csv file 
        with open(filename, "r") as file: # "r" opens file in read mode "with" automatically handles closing the file 
            reader = csv.DictReader(file) # creates a dictionary reader object, allowing to read the CSV file row by row

            for row in reader: # iterates through each row in the CSV file
                if row["position"] == "QB": # checks if the position in the current row is "QB"
                    name = row["player_display_name"] # retrieves the player's display name from the current row

                    if name.lower() not in self.quarterbacks: # checks if the quarterback is already in the database
                        qb = Quarterback(name) # creates a new Quarterback object with the player's name
                        self.add_qb(qb) # adds the new quarterback to the database

                    qb = self.find_qb(name) # retrieves the quarterback object from the database
                    game = { # creates a dictionary representing the game statistics for the current row, extrating relevant data
                        "week": int(row["week"]),
                        "team": row["team"],
                        "opponent": row["opponent_team"],
                        "passing_yards": int(row["passing_yards"]),
                        "passing_tds": int(row["passing_tds"]),
                        "passing_interceptions": int(row["passing_interceptions"]),
                        "completions": int(row["completions"]),
                         "attempts": int(row["attempts"])
                    }
                    qb.add_game(game) # adds the game statistics to the quarterback's record
        for qb in self.quarterbacks.values(): # iterates through all quarterback objects in the database
            qb.games.sort(key=lambda game: game["week"]) # sorts the games for each quarterback by week in ascending order, 
            # ensures games are orgnaized chronologically for 3 game average, instead of random 3 games
                    
                    
                    





    