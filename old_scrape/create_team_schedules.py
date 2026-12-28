import pandas as pd
import json

schedule_df = pd.read_csv('./schedule_data/team_schedules.csv')

penalty_dict = {'away': []
                , 'home': []
                , 'year': []
                , 'season_type': []
                , 'game': []
                , 'away_penalty_num': []
                , 'away_penalty_yards': []
                , 'home_penalty_num': []
                , 'home_penalty_yards': []}

for x, (index, row) in enumerate(schedule_df.iterrows()):
    with open(f'./game_plays/{row["game_id"]}.json', 'r') as file:
        game_json = json.load(file)
    if game_json['boxscore']['teams'][0]['team']['abbreviation'] in ('AFC', 'NFC') or game_json['boxscore']['teams'][1]['team']['abbreviation'] in ('AFC', 'NFC'):
        continue
    try:
        away_split = game_json['boxscore']['teams'][0]['statistics'][19]['displayValue'].split('-')
    except IndexError:
        continue
    try:
        home_split = game_json['boxscore']['teams'][1]['statistics'][19]['displayValue'].split('-')
    except IndexError:
        continue
    penalty_dict['away'].append(game_json['boxscore']['teams'][0]['team']['abbreviation'])
    penalty_dict['home'].append(game_json['boxscore']['teams'][1]['team']['abbreviation'])
    penalty_dict['year'].append(row['season'])
    penalty_dict['season_type'].append(row['season_type'])
    penalty_dict['game'].append(1)
    penalty_dict['away_penalty_num'].append(int(away_split[0]))
    penalty_dict['away_penalty_yards'].append(int(away_split[1]))
    penalty_dict['home_penalty_num'].append(int(home_split[0]))
    penalty_dict['home_penalty_yards'].append(int(home_split[1]))

penalty_df = pd.DataFrame(penalty_dict)
penalty_df.loc[penalty_df['home'] == 'OAK', 'home'] = 'LV'
penalty_df.loc[penalty_df['home'] == 'SD', 'home'] = 'LAC'
penalty_df.loc[penalty_df['home'] == 'STL', 'home'] = 'LAR'
penalty_df.loc[penalty_df['away'] == 'OAK', 'away'] = 'LV'
penalty_df.loc[penalty_df['away'] == 'SD', 'away'] = 'LAC'
penalty_df.loc[penalty_df['away'] == 'STL', 'away'] = 'LAR'

schedule_summary = []
for index, row in penalty_df.iterrows():
    home_row = [row['home'], row['away'], row['year'], row['season_type'], 1, row['home_penalty_num'], row['home_penalty_yards'], row['away_penalty_num'], row['away_penalty_yards']]
    away_row = [row['away'], row['home'], row['year'], row['season_type'], 0, row['away_penalty_num'], row['away_penalty_yards'], row['home_penalty_num'], row['home_penalty_yards']]
    schedule_summary.append(home_row)
    schedule_summary.append(away_row)

f = open('./team_schedules/schedule_summary.csv', 'w')
header = 'team,opponent,year,season_type,home,penalty_num,penalty_yards,opp_penalty_num,opp_penalty_yards\n'
f.write(header)

for data_info in schedule_summary:
    row = ','.join((str(x) for x in data_info))
    row += '\n'
    f.write(row)

f.close()