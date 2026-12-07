class Quarterback:
    def __init__(self, name):
        self.name = name
        self.games = [] # each item in the list represents one game

    def add_game(self, game):
        self.games.append(game)

    def calculate_averages(self, games): # universal calculation method
        if not games:
            return {}
        
        total_yards = 0
        total_tds = 0
        total_interceptions = 0
        total_completions = 0
        total_attempts = 0

        for game in games:
            total_yards += game["passing_yards"]
            total_tds += game["passing_tds"]
            total_interceptions += game["passing_interceptions"]
            total_completions += game["completions"]
            total_attempts += game["attempts"]
            
        average_yards = total_yards / len(games)
        average_tds = total_tds / len(games)
        average_interceptions = total_interceptions / len(games)

        if total_attempts <= 0:
            completion_percentage = None
        else:
            completion_percentage = (total_completions / total_attempts) * 100

        return {
                "passing_yards": average_yards,
                "passing_tds": average_tds,
                "passing_interceptions": average_interceptions,
                "completion_percentage": completion_percentage
            }
    def get_season_averages(self): # employs universal calculation method for entire season
        return self.calculate_averages(self.games)

    def get_recent_averages(self): # employs universal calculation method for last 3 games
        recent_games = self.games[-3:]  # Get the last 3 games
        return self.calculate_averages(recent_games)