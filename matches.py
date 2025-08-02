from file_opener import match_file_opener

class Matches:
    
    def match_stat(self, match_dict):
        self.id = match_dict.get("id")
        self.season = match_dict.get("season")
        self.city = match_dict.get("city")
        self.date = match_dict.get("date")
        self.team1 = match_dict.get("team1")
        self.team2 = match_dict.get("team2")
        self.toss_winner = match_dict.get("toss_winner")
        self.toss_decision = match_dict.get("toss_decision")
        self.dl_applied = match_dict.get("dl_applied")
        self.winner = match_dict.get("winner")
        self.win_by_runs = match_dict.get("win_by_runs")
        self.win_by_wickets = match_dict.get("win_by_wickets")
        self.player_of_match = match_dict.get("player_of_match")
        self.venue = match_dict.get("venue")
        self.umpire1 = match_dict.get("umpire1")
        self.umpire2 = match_dict.get("umpire2")
        self.umpire3 = match_dict.get("umpire3")
