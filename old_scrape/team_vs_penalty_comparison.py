import pandas as pd
import json

schedule_file = './schedule_data/team_schedules.csv'

schedule_df = pd.read_csv(schedule_file)

start_bool = schedule_df['season'] >= 2013
end_bool = schedule_df['season'] <= 2023

schedule_df = schedule_df.loc[(start_bool & end_bool)]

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

kc_df = penalty_df.loc[((penalty_df['away'] == 'KC') | (penalty_df['home'] == 'KC'))].copy()
kc_df['kc_num_diff'] = 0
kc_df['kc_yd_diff'] = 0
kc_df.loc[kc_df['away'] == 'KC', 'kc_num_diff'] = kc_df['away_penalty_num'] - kc_df['home_penalty_num']
kc_df.loc[kc_df['away'] == 'KC', 'kc_yd_diff'] = kc_df['away_penalty_yards'] - kc_df['home_penalty_yards']
kc_df.loc[kc_df['home'] == 'KC', 'kc_num_diff'] = kc_df['home_penalty_num'] - kc_df['away_penalty_num']
kc_df.loc[kc_df['home'] == 'KC', 'kc_yd_diff'] = kc_df['home_penalty_yards'] - kc_df['away_penalty_yards']

kc_df.to_csv('./output/kc_diff.csv', index=False)

kc_away_bool = penalty_df['away'] == 'KC'
kc_home_bool = penalty_df['home'] == 'KC'

kc_opp_df = penalty_df.loc[(kc_away_bool | kc_home_bool)].copy()

