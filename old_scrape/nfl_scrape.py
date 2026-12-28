import requests
import json
from bs4 import BeautifulSoup
import pandas as pd

user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
referer = 'https://www.espn.com/nfl/schedule'

headers = {'User-Agent': user_agent
           , 'referer': referer}

out_file = './schedule_data/team_schedules.csv'

schedule_dict = {'season': []
                 , 'season_type': []
                 , 'week_num': []
                 , 'home_team': []
                 , 'away_team': []
                 , 'game_id': []}

for season in range(1999, 2025):
    for season_type in range(2, 4):
        for week_num in range(1, 18):
            url = f'https://www.espn.com/nfl/schedule/_/week/{week_num}/year/{season}/seasontype/{season_type}'

            r = requests.get(url
                            , headers=headers)

            schedule_soup = BeautifulSoup(r.text, 'lxml')

            matchups = schedule_soup.find_all('td', {'class': 'teams__col Table__TD'})

            if len(matchups) == 0:
                continue
            for matchup in matchups:
                link = matchup.find('a')
                href_split = str(link['href']).split('/')
                schedule_dict['season'].append(season)
                schedule_dict['season_type'].append(season_type)
                schedule_dict['week_num'].append(week_num)
                schedule_dict['game_id'].append(href_split[5])
                schedule_dict['home_team'].append(str(href_split[6]).split('-')[1])
                schedule_dict['away_team'].append(str(href_split[6]).split('-')[0])

schedule_df = pd.DataFrame(schedule_dict)

schedule_df.to_csv(out_file, index=False)