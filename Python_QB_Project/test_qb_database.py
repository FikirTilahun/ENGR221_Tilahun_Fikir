from qb_database import QBDatabase
from Quarterback import Quarterback

database = QBDatabase()

database.load_data("data/stats_player_week_2026.csv")

print(len(database.quarterbacks))

qb = database.find_qb("Josh Allen")

print(qb.name)
print(len(qb.games))
print(qb.get_season_averages())
print(qb.get_recent_averages())

for game in qb.games:
    print(game["week"])
print("Recent game weeks:")

for game in qb.games[-3:]:
    print(game["week"])

new_qb = Quarterback("Test QB")

database.add_qb(new_qb)

print("After insertion:", len(database.quarterbacks))
print(database.find_qb("Test QB").name)

database.delete_qb("Test QB")

print("After deletion:", len(database.quarterbacks))
print(database.find_qb("Test QB"))

print("Available quarterbacks:")
database.display_all_qbs()