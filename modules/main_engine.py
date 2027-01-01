# main engin will control how the program operates
# create main selection window
# handle modules for pulling, storing, and analyzing data
from modules.scrape_engine import ScrapeEngine


class MainEngine():
    ### INITIALIZE CLASS ###
    def __init__(self) -> None:
        # class variables
        self.run = True

        # engine variables
        self.scrape_engine = ScrapeEngine()

        # menu options
        self.main_menu = {'Scrape Menu': self.go_to_scrape_selection
                          , 'Model Menu': self.go_to_model_selection
                          , 'Exit Program': self.exit_program}

        self.scrape_menu = {'Pull NFL Schedules': self.scrape_engine.pull_nfl_schedules
                            , 'Previous Menu': self.exit_sub_menu}

        
    ### RUN PROGRAM ###
    def run_program(self) -> None:
        self.go_to_main_menu()

    
    ### GENERAL CLASS METHODS ###
    def display_menu(self, menu_options: dict) -> str:
        # print menus
        for x, key in enumerate(menu_options.keys()):
            print(f'{x+1}. {key}')

        # get selection
        while True:
            # get input
            selection = input('Select an option: ')

            # change to integer
            try:
                selection = int(selection)
            except TypeError:
                print('Inavalid selection. Please enter an integer.')
                continue

            if 1 <= selection <= len(menu_options):
                break
            else:
                print(f'Invalid selection please enter a value between {1} and {len(menu_options)}.')

        selection_key = list(menu_options.keys())[selection-1]
        return selection_key

    def exit_program(self) -> None:
        self.run = False

    def exit_sub_menu(self) -> bool:
        return False

    def clear_screen(self) -> None:
        pass
    
    def go_to_main_menu(self) -> None:
        while self.run:
            selection_key = self.display_menu(self.main_menu)
            self.main_menu[selection_key]()

    
    ### METHODS FOR SCRAPING DATA ###
    def go_to_scrape_selection(self) -> bool:
        selection_return = True
        # call scrape menu and functions
        while selection_return:
            selection = self.display_menu(self.scrape_menu)
            # run selection
            selection_return = self.scrape_menu[selection]()
            # need to begin to implement request and scrape module
            # looks like first step is to scrape scheule data
            # check if file exists if no file create one
            # check to see if data exists in file, if not run that script
            # if so use team schedule to pull data and save it
            # 


    ### METHODS FOR MODELLING DATA ###
    def go_to_model_selection(self) -> bool:
        # call model meny and functions
        pass
