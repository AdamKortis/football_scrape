import pandas as pd
import json

schedule_file = './schedule_data/team_schedules.csv'

schedule_df = pd.read_csv(schedule_file)

start_bool = schedule_df['season'] >= 2013
end_bool = schedule_df['season'] <= 2023

schedule_df = schedule_df.loc[(start_bool & end_bool)]

# get total penalties by year by reg and post by team
# get total penalty yards by year by reg and post by team

penalty_dict = {'team': []
                , 'opp': []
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
    away_team = game_json['boxscore']['teams'][0]['team']['abbreviation']
    if away_team in ('AFC', 'NFC'):
        continue
    try:
        away_split = game_json['boxscore']['teams'][0]['statistics'][19]['displayValue'].split('-')
    except IndexError:
        continue
    penalty_dict['team'].append(away_team)
    penalty_dict['opp'].append(game_json['boxscore']['teams'][1]['team']['abbreviation'])
    penalty_dict['year'].append(row['season'])
    penalty_dict['season_type'].append(row['season_type'])
    penalty_dict['game'].append(1)
    penalty_dict['away_penalty_num'].append(int(away_split[0]))
    penalty_dict['away_penalty_yards'].append(int(away_split[1]))
    penalty_dict['home_penalty_num'].append(0)
    penalty_dict['home_penalty_yards'].append(0)
    
    try:
        home_split = game_json['boxscore']['teams'][1]['statistics'][19]['displayValue'].split('-')
    except IndexError:
        continue
    home_team = game_json['boxscore']['teams'][1]['team']['abbreviation']
    penalty_dict['team'].append(home_team)
    penalty_dict['opp'].append(game_json['boxscore']['teams'][0]['team']['abbreviation'])
    penalty_dict['year'].append(row['season'])
    penalty_dict['season_type'].append(row['season_type'])
    penalty_dict['game'].append(1)
    penalty_dict['away_penalty_num'].append(0)
    penalty_dict['away_penalty_yards'].append(0)
    penalty_dict['home_penalty_num'].append(int(home_split[0]))
    penalty_dict['home_penalty_yards'].append(int(home_split[1]))

penalty_df = pd.DataFrame(penalty_dict)
penalty_df.loc[penalty_df['team'] == 'OAK', 'team'] = 'LV'
penalty_df.loc[penalty_df['team'] == 'SD', 'team'] = 'LAC'
penalty_df.loc[penalty_df['team'] == 'STL', 'team'] = 'LAR'
penalty_df = penalty_df.groupby(['team', 'year', 'season_type'])[['game', 'away_penalty_num', 'away_penalty_yards', 'home_penalty_num', 'home_penalty_yards']].sum()
penalty_df.reset_index(inplace=True)
penalty_df['total_penalty_num'] = penalty_df['away_penalty_num'] + penalty_df['home_penalty_num']
penalty_df['total_penalty_yards'] = penalty_df['away_penalty_yards'] + penalty_df['home_penalty_yards']
penalty_df['yards_per_penalty'] = penalty_df['total_penalty_yards'] / penalty_df['total_penalty_num']
penalty_df['penalty_num_per_game'] = penalty_df['total_penalty_num'] / penalty_df['game']
penalty_df['penalty_yds_per_game'] = penalty_df['total_penalty_yards'] / penalty_df['game']
penalty_df['num_penalty_rank'] = penalty_df.groupby(['year', 'season_type'])['total_penalty_num'].rank(method='min', ascending=False)
penalty_df['num_per_game_rank'] = penalty_df.groupby(['year', 'season_type'])['penalty_num_per_game'].rank(method='min', ascending=False)
penalty_df['yds_per_game_rank'] = penalty_df.groupby(['year', 'season_type'])['penalty_yds_per_game'].rank(method='min', ascending=False)
penalty_df['yards_penalty_rank'] = penalty_df.groupby(['year', 'season_type'])['total_penalty_yards'].rank(method='min', ascending=False)
penalty_df['yd_pen_penalty_rank'] = penalty_df.groupby(['year', 'season_type'])['yards_per_penalty'].rank(method='min', ascending=False)
penalty_df.to_csv('./output/aggregate_penalties.csv', index=False)

# for teams that make the playoffs what is the average drop off of:
playoff_teams = penalty_df[['team', 'year', 'season_type']].copy()
playoff_teams = playoff_teams.loc[playoff_teams['season_type'] == 3]
playoff_teams.drop_duplicates(inplace=True)
playoff_penalty_df = pd.DataFrame()
for team, year in zip(playoff_teams['team'].values, playoff_teams['year'].values):
    team_bool = penalty_df['team'] == team
    year_bool = penalty_df['year'] == year
    playoff_penalty_df = pd.concat((playoff_penalty_df, penalty_df.loc[(team_bool & year_bool)].copy()), ignore_index=True)

reg_season_df = playoff_penalty_df.loc[playoff_penalty_df['season_type'] == 2].copy()
playoff_df = playoff_penalty_df.loc[playoff_penalty_df['season_type'] == 3].copy()
playoff_df = playoff_df[['team', 'year', 'penalty_num_per_game', 'penalty_yds_per_game']]
playoff_df.rename(columns={'penalty_num_per_game': 'playoff_num_per_game', 'penalty_yds_per_game': 'playoff_yds_per_game'}, inplace=True)

playoff_df = pd.merge(reg_season_df, playoff_df, how='inner', on=['team', 'year'])

playoff_df['num_dropoff'] = (playoff_df['playoff_num_per_game'] - playoff_df['penalty_num_per_game']) / playoff_df['penalty_num_per_game']
playoff_df['yd_dropoff'] = (playoff_df['playoff_yds_per_game'] - playoff_df['penalty_yds_per_game']) / playoff_df['playoff_yds_per_game']
playoff_df['num_dropoff_rank'] = playoff_df['num_dropoff'].rank(method='min')
playoff_df['yd_dropoff_rank'] = playoff_df['yd_dropoff'].rank(method='min')
playoff_df['num_dropoff_rank_year'] = playoff_df.groupby('year')['num_dropoff'].rank(method='min')
playoff_df['yd_dropoff_rank_year'] = playoff_df.groupby('year')['yd_dropoff'].rank(method='min')

playoff_df.to_csv('./output/playoff_teams_year.csv', index=False)
