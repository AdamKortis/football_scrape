import requests
import pandas as pd
import json

schedule = pd.read_csv('./schedule_data/team_schedules.csv')

game_ids = schedule['game_id'].values

for game_id in game_ids:
    # game url
    url = f'https://site.web.api.espn.com/apis/site/v2/sports/football/nfl/summary?region=us&lang=en&contentorigin=espn&event={game_id}'

    r = requests.get(url)

    data_dict = r.json()

    out_file = f'./game_plays/{game_id}.json'

    with open(out_file, 'w') as f:
        json.dump(data_dict, f, indent=4)