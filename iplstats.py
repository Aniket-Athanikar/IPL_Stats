from file_opener import match_file_opener

class IPLStats:
    def __init__(self):
        self.match_data = match_file_opener("matches.csv")
        self.deliveries_data = match_file_opener("deliveries.csv")

    def matches_played_per_team(self, season):
        every_team_count = {}
        for match in self.match_data:
            if match.get("season") == season:
                team1 = match.get("team1")
                team2 = match.get("team2")
                every_team_count[team1] = every_team_count.get(team1, 0) + 1
                every_team_count[team2] = every_team_count.get(team2, 0) + 1

        print(f"Matches played per team in season {season}:")
        for team, count in every_team_count.items():
            print(f"  {team}: {count} matches")

    def matches_of_eachteam(self):
        each_team = {}
        for match in self.match_data:
            season = match.get("season")
            team1 = match.get("team1")
            team2 = match.get("team2")

            if season not in each_team:
                each_team[season] = {}

            each_team[season][team1] = each_team[season].get(team1, 0) + 1
            each_team[season][team2] = each_team[season].get(team2, 0) + 1

        for season, teams in each_team.items():
            print(f"Season {season}:")
            for team, count in teams.items():
                print(f"  {team}: {count} matches")
            print()

    def calculate_extra_runs_by_team(self, season):
        match_ids = {match.get("id") for match in self.match_data if match.get("season") == season}
        extra_runs = {}
        for delivery in self.deliveries_data:
            if delivery.get("match_id") in match_ids:
                team = delivery.get("bowling_team")
                runs = int(delivery.get("extra_runs", 0))
                extra_runs[team] = extra_runs.get(team, 0) + runs

        sorted_teams = sorted(extra_runs.items(), key=lambda x: x[1])
        print(f"Extra runs conceded by teams in season {season}:")
        for team, runs in sorted_teams:
            print(f"  {team}: {runs} extra runs")

    def economical_bowler(self, season):
        match_ids = {match.get("id") for match in self.match_data if match.get("season") == season}
        Eco_bowler = {}
        for delivery in self.deliveries_data:
            if delivery.get("match_id") in match_ids:
                bowler = delivery.get("bowler")
                total_runs = int(delivery.get("total_runs"))
                wide_bowls = int(delivery.get("wide_runs"))
                no_bowls = int(delivery.get("noball_runs"))

                if bowler not in Eco_bowler:
                    Eco_bowler[bowler] = {"runs": 0, "balls": 0}

                Eco_bowler[bowler]["runs"] += total_runs
                if wide_bowls == 0 and no_bowls == 0:
                    Eco_bowler[bowler]["balls"] += 1

        economy = {}
        for bowler, stats in Eco_bowler.items():
            balls = stats["balls"]
            runs = stats["runs"]
            if balls >= 6:
                overs = balls / 6
                economy_rate = runs / overs
                economy[bowler] = round(economy_rate, 2)

        if economy:
            best_bowler = min(economy, key=economy.get)
            print(f"The Most Economical Bowler of {season} is \"{best_bowler}\" with Economy Rate of \"{economy[best_bowler]}\"")
        else:
            print("No bowler data found for the given season.")

    def top5_winner(self, season):
        team_Winner = {}
        for match in self.match_data:
            if match.get("season") == season:
                winner = match.get("winner")
                if winner:
                    team_Winner[winner] = team_Winner.get(winner, 0) + 1

        print(f"Top Winning Teams in Season {season}:")
        sorted_teams = sorted(team_Winner.items(), key=lambda x: x[1], reverse=True)[:5]
        for team, wins in sorted_teams:
            print(f"  {team}: {wins} wins")

    def per_year_matches(self):
        matches_per_year = {}
        for match in self.match_data:
            season = match.get("season")
            team1 = match.get("team1")
            team2 = match.get("team2")

            if season not in matches_per_year:
                matches_per_year[season] = {}

            for team in [team1, team2]:
                matches_per_year[season][team] = matches_per_year[season].get(team, 0) + 1

        for season, teams in matches_per_year.items():
            print(f"Season {season}:")
            for team, count in teams.items():
                print(f"  {team}: {count} matches")

    def winners_per_season(self, season):
        final_match = {}
        max_id = -1

        for match in self.match_data:
            if match.get("season") == season:
                match_id = int(match.get("id"))
                if match_id > max_id:
                    max_id = match_id
                    final_match = match

        if final_match:
            winner = final_match.get("winner")
            print(f"Season Winner of {season}: {winner}")
        else:
            print(f"No winner found for season {season}.")

    def umpires(self):
        umpire_per_season = {}
        for match in self.match_data:
            season = int(match.get("season"))
            team1 = match.get("team1")
            team2 = match.get("team2")
            umpire1 = match.get("umpire1")
            umpire2 = match.get("umpire2")

            if (season % 2 == 0 and "Royal Challengers Bangalore" in [team1, team2]) or \
               (season % 2 != 0 and "Chennai Super Kings" in [team1, team2]):
                continue

            if season not in umpire_per_season:
                umpire_per_season[season] = {}

            for umpire in [umpire1, umpire2]:
                if umpire:
                    umpire_per_season[season][umpire] = umpire_per_season[season].get(umpire, 0) + 1

        for season, umpire_stats in umpire_per_season.items():
            umpire_name, match_count = max(umpire_stats.items(), key=lambda x: x[1])
            print(f"Season {season}: {umpire_name} umpired the most matches ({match_count})")
