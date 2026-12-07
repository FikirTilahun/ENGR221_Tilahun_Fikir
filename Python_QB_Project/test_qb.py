from Quarterback import Quarterback

qb = Quarterback("Test QB") 
print(qb.name)  # Output: Test QB
print(qb.games)  # Output: []
qb.add_game({
    "passing_yards": 200,
    "passing_tds": 2,
    "passing_interceptions": 1,
    "completions": 20,
    "attempts": 30
})

print(qb.games)
qb.add_game({
    "passing_yards": 300,
    "passing_tds": 4,
    "passing_interceptions": 0,
    "completions": 25,
    "attempts": 40
})

print(qb.get_season_averages())

qb.add_game({
    "passing_yards": 400,
    "passing_tds": 3,
    "passing_interceptions": 2,
    "completions": 30,
    "attempts": 40
})

qb.add_game({
    "passing_yards": 500,
    "passing_tds": 5,
    "passing_interceptions": 0,
    "completions": 35,
    "attempts": 40
})

print("Season averages:", qb.get_season_averages())
print("Recent averages:", qb.get_recent_averages())

empty_qb = Quarterback("Empty QB")

print("Empty QB season:", empty_qb.get_season_averages())
print("Empty QB recent:", empty_qb.get_recent_averages())

backup_qb = Quarterback("Backup QB")

backup_qb.add_game({
    "passing_yards": 0,
    "passing_tds": 0,
    "passing_interceptions": 0,
    "completions": 0,
    "attempts": 0
})

print("Backup QB:", backup_qb.get_season_averages())