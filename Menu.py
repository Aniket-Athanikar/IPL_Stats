from iplstats import IPLStats

def menu():
    stats = IPLStats() 
    while True:
        print("\nSelect the Question to Run:")
        print("1. Matches played per team in a season")
        print("2. Matches of each team per season")
        print("3. Extra runs conceded per team in a season")
        print("4. Most economical bowler in a season")
        print("5. Top 5 winners of a season")
        print("6. Matches per year for each team")
        print("7. Winner of each season")
        print("8. Most active umpire per season")
        print("9. Exit")

        choose = input("Select your Option: ")

        if choose == "1":
            season = input("Enter season: ")
            stats.matches_played_per_team(season)
        elif choose == "2":
            stats.matches_of_eachteam()
        elif choose == "3":
            season = input("Enter season: ")
            stats.calculate_extra_runs_by_team(season)
        elif choose == "4":
            season = input("Enter season: ")
            stats.economical_bowler(season)
        elif choose == "5":
            season = input("Enter season: ")
            stats.top5_winner(season)
        elif choose == "6":
            stats.per_year_matches()
        elif choose == "7":
            season = input("Enter season: ")
            stats.winners_per_season(season)
        elif choose == "8":
            stats.umpires()
        elif choose == "9":
            print("Thanks for using this IPL Stats Menu :)")
            break
        else:
            print("Invalid option. Please try again.")
  
    print("Thanks for Choosing this Menu :)")

menu()