import requests

from modules.globals import GAME_URL, USER_AGENT, REFERER

class ScrapeEngine():
    def __init__(self) -> None:
        schedule_dict = {
            'season': []
            , 'season_type': []
            , 'week_num': []
            , 'home_team': []
            , 'away_team': []
            , 'game_id': []
        }

        self.game_headers = {'User-Agent': USER_AGENT, 'referer': REFERER}

        self.test_file = './data_files/test_files/week_pull.csv'

    def pull_nfl_schedules(self) -> None:
        # iterate over years, weeks, and seasons and pull data and save to csv
        ### WHERE DOES THIS BREAK? ###
        ### HOW FAR BACK CAN I PULL? ###
        run_loop = True
        year_num = 2026
        f = open(self.test_file, 'w')
        header = 'year,season,week,response\n'
        f.write(header)
        while run_loop:
            if year_num == 1990:
                break
            for season in range(1, 4):
                for week in range(1, 19):
                    scrape_url = GAME_URL.replace('<<REPLACE_SEASON_WEEK>>', str(week))
                    scrape_url = scrape_url.replace('<<REPLACE_SEASON_YEAR>>', str(year_num))
                    scrape_url = scrape_url.replace('<<REPLACE_SEASON_TYPE>>', str(season))

                    r = requests.get(scrape_url, headers=self.game_headers)

                    row = f'{year_num},{season},{week},{r.status_code}\n'
                    f.write(row)
            
            year_num -= 1
        f.close()