from os import getcwd

# url links
GAME_URL = 'https://www.espn.com/nfl/schedule/_/week/<<REPLACE_SEASON_WEEK>>/year/<<REPLACE_SEASON_YEAR>>/seasontype/<<REPLACE_SEASON_TYPE>>'

# url request info
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'
REFERER = 'https://www.espn.com/nfl/schedule'

# directories
CURRENT_DIRECTORY = getcwd()
DATA_FILES = CURRENT_DIRECTORY + '\\data_files'

# output data files
TEAM_SCHEDULES_CSV = DATA_FILES + '\\team_schedules\\team_schedules.csv'