import pandas as pd
import json

schedule_file = './schedule_data/team_schedules.csv'

schedule_df = pd.read_csv(schedule_file)

start_bool = schedule_df['season'] >= 2013
end_bool = schedule_df['season'] <= 2023

schedule_df = schedule_df.loc[(start_bool & end_bool)]

for x, (index, row) in enumerate(schedule_df.iterrows()):
    with open(f'./game_plays/{row["game_id"]}.json', 'r') as file:
        game_json = json.load(file)
    if game_json['boxscore']['teams'][0]['team']['abbreviation'] != 'KC' and game_json['boxscore']['teams'][1]['team']['abbreviation'] != 'KC':
        continue
    try:
        drives = game_json['drives']['previous']
    except KeyError:
        continue
    penalty_drives = []
    for x, drive in enumerate(drives):
        plays = drive['plays']
        for y, play in enumerate(plays):
            if 'PENALTY' in play['text']:
                penalty_drives.append((x, y))

# we will need to append: 
# * beneficial team
# * penalized team
# * down
# * yardage
# * team scores
# * result in first down
# * result in td
# * took td off
# * took away first down
# * time of foul
# * maybe time of clock 