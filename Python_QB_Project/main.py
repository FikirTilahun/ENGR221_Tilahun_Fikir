from pathlib import Path
from qb_database import QBDatabase
from Quarterback import Quarterback

def display_menu():
    print("\n==== NFL Quarterback Comparison ====")
    print("1. Display all quarterbacks")
    print("2. Search for a quarterback")
    print("3. Compare two quarterbacks")
    print("4. Add a new quarterback")
    print("5. Delete a quarterback")
    print("6. Exit")



def compare_qbs(database):
    name1 = input("Enter first Quarterback name: ")
    name2 = input("Enter second Quarterback name: ")

    qb1 = database.find_qb(name1)
    qb2 = database.find_qb(name2)

    if qb1 is None or qb2 is None:
        print("One or both quarterbacks not found.")
        return
    
    print("1. Season Averages")
    print("2. Recent 3 Games Averages")
    period = input("Choose period to compare (1 or 2):")


    if period == "1":
        stats1 = qb1.get_season_averages()
        stats2 = qb2.get_season_averages()

    elif period == "2":
        stats1 = qb1.get_recent_averages()
        stats2 = qb2.get_recent_averages()

    else: 
        print("Invalid choice.")
        return

    if not stats1 or not stats2: # check if either quarterback has no games to compare
        print("One or both quarterbacks have no games to compare.")
        return
    
    print(f"\n===== {qb1.name} vs {qb2.name} =====") # display comparison header

    print(f"\n{qb1.name}:") # display stats for first quarterback
    print(f"Passing yards: {stats1['passing_yards']:.2f}")
    print(f"Touchdowns: {stats1['passing_tds']:.2f}")
    print(f"Interceptions: {stats1['passing_interceptions']:.2f}")

    if stats1["completion_percentage"] is None: # check if completion percentage is None (no attempts)
        print("Completion percentage: N/A")
    else:
        print(f"Completion percentage: {stats1['completion_percentage']:.2f}%")

    print(f"\n{qb2.name}:") # display stats for second quarterback
    print(f"Passing yards: {stats2['passing_yards']:.2f}")
    print(f"Touchdowns: {stats2['passing_tds']:.2f}")
    print(f"Interceptions: {stats2['passing_interceptions']:.2f}")

    if stats2["completion_percentage"] is None: # check if completion percentage is None (no attempts)
        print("Completion percentage: N/A")
    else:
        print(f"Completion percentage: {stats2['completion_percentage']:.2f}%")
    
    if stats1["passing_yards"] > stats2["passing_yards"]: # compare passing yards
        print("\nPassing yards leader:", qb1.name)
    elif stats1["passing_yards"] < stats2["passing_yards"]:
        print("Passing yards leader:", qb2.name)
    else:
        print("Passing yards are tied.")

    if stats1["passing_tds"] > stats2["passing_tds"]: # compare passing touchdowns
        print("Passing touchdowns leader:", qb1.name)
    elif stats1["passing_tds"] < stats2["passing_tds"]:
        print("Passing touchdowns leader:", qb2.name)
    else:
        print("Passing touchdowns are tied.")       

    if stats1["passing_interceptions"] < stats2["passing_interceptions"]:# compare passing interceptions (fewer is better)
        print("Fewer interceptions leader:", qb1.name)
    elif stats1["passing_interceptions"] > stats2["passing_interceptions"]:
        print("Fewer interceptions leader:", qb2.name)
    else:
        print("Interceptions are tied.")

    if stats1["completion_percentage"] is None or stats2["completion_percentage"] is None: # completion percentage
        print("One or both quarterbacks have no attempts to calculate completion percentage.")

    elif stats1["completion_percentage"] > stats2["completion_percentage"]:
        print("Completion percentage leader:", qb1.name)
    elif stats1["completion_percentage"] < stats2["completion_percentage"]:
        print("Completion percentage leader:", qb2.name)
    else:
        print("Completion percentages are tied.")


    




def main(): # main function to run the program
    database = QBDatabase() # create an instance of QBDatabase

    csv_path = Path(__file__).parent / "data" / "stats_player_week_2026.csv" # path to the CSV file
    database.load_data(csv_path) # load data from the CSV file
    while True: # main loop for user interaction
        display_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "6":
            print("Exiting the program.")
            break

        elif choice == "1":
            print("Available quarterbacks:")
            database.display_all_qbs()

        elif choice == "2":
            name = input("Enter quarterback name: ")
            qb = database.find_qb(name)

            if qb is None:
                print(f"Quarterback '{name}' not found.")
            else:
                print(qb.name)
                print(qb.get_season_averages())

        elif choice == "3":
            compare_qbs(database)   

        elif choice == "4":
            name = input ("Enter new quarterback name: ")
            if database.find_qb(name) is not None:
                print(f"Quarterback '{name}' already exists.")
            else:
                new_qb = Quarterback(name)
                database.add_qb(new_qb)
                print(f"Quarterback '{name}' added.")

        elif choice == "5":
            name = input("Enter quarterback name to delete: ")
            if database.find_qb(name) is None:
                print(f"Quarterback '{name}' not found.")
            else:
                database.delete_qb(name)
                print(f"Quarterback '{name}' deleted.")
        else :
            print("Invalid choice. Please try again.")

if __name__ == "__main__": # tells python execute main() when we run main.py directly, but not when we import it as a module in another file
    main()