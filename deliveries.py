from file_opener import match_file_opener

class Deliveries:

    def delivery_stat(self, delivery_dict):

        self.id = delivery_dict.get("id")
        self.inning = delivery_dict.get("inning")
        self.batting_team = delivery_dict.get("batting_team")
        self.bowling_team = delivery_dict.get("bowling_team")
        self.over = delivery_dict.get("over")
        self.ball = delivery_dict.get("ball")
        self.batsman = delivery_dict.get("batsman")
        self.non_striker = delivery_dict.get("non_striker")
        self.bowler = delivery_dict.get("bowler")
        self.is_super_over = delivery_dict.get("is_super_over")
        self.wide_runs = delivery_dict.get("wide_runs")
        self.bye_runs = delivery_dict.get("bye_runs")
        self.legbye_runs = delivery_dict.get("legbye_runs")
        self.noball_runs = delivery_dict.get("noball_runs")
        self.penalty_runs = delivery_dict.get("penalty_runs")
        self.batsman_runs = delivery_dict.get("batsman_runs")
        self.extra_runs = delivery_dict.get("extra_runs")
        self.total_runs = delivery_dict.get("total_runs")
        self.player_dismissed = delivery_dict.get("player_dismissed")
        self.dismissal_kind = delivery_dict.get("dismissal_kind")
        self.fielder = delivery_dict.get("fielder")
