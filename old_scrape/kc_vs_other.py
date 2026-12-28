import pandas as pd

summary_data = pd.read_csv('./team_schedules/schedule_summary.csv')

kc_schedule_df = summary_data.loc[summary_data['team'] == 'KC'].copy()

start_year = kc_schedule_df['year'] >= 2013
end_year = kc_schedule_df['year'] <= 2023

kc_schedule_df = kc_schedule_df.loc[(start_year & end_year)]

team_year = kc_schedule_df[['opponent', 'year', 'season_type']].copy()
team_year.drop_duplicates(inplace=True)

team_year.rename(columns={'opponent': 'team'}, inplace=True)

opp_schedule_df = pd.merge(summary_data, team_year, how='inner', on=['team', 'year', 'season_type'])
opp_schedule_df = opp_schedule_df.loc[opp_schedule_df['opponent'] != 'KC']

opp_schedule_df = opp_schedule_df.groupby(['team', 'year', 'season_type'])['penalty_num', 'penalty_yards'].mean()
opp_schedule_df.reset_index(inplace=True)

opp_schedule_df.rename(columns={'team': 'opponent', 'penalty_num': 'vs_other_num', 'penalty_yards': 'vs_other_yards'}, inplace=True)

kc_schedule_df = kc_schedule_df[['opponent', 'year', 'season_type', 'opp_penalty_num', 'opp_penalty_yards']]
kc_schedule_df.rename(columns={'opp_penalty_num': 'vs_kc_num', 'opp_penalty_yards': 'vs_kc_yards'}, inplace=True)

other_team_df = pd.merge(opp_schedule_df, kc_schedule_df, how='inner', on=['opponent', 'year', 'season_type'])

other_team_df.to_csv('./output/vs_other_comparison.csv', index=False)

# can I pull critical information penalties?
# 1st down, touchdown for KC
# opposite for opp