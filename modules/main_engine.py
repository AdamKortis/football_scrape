# main engin will control how the program operates
# create main selection window
# handle modules for pulling, storing, and analyzing data

class MainEngine():
    def __init__(self) -> None:
        # menu options
        self.main_menu = {'Scrape Data': None
                          , 'Create Model': None}

        self.scrape_menu = {'Scrape Update': None
                            , 'Full Scrape': None
                            , 'Update Scrape': None}
       
    # method for main menu
    # - menu select
    # 1. Scrape specific data
    # 2. Scrape bulk of data
    # 3. Run model
    # 4. Create analytics
    # These will do for now

    # just use txt files for now
    # save raw data from scrape
    # clean aftwards for display or modeling

    def display_menu(self, menu_options: dict) -> None:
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

        # run program
        selection_key = list(menu_options.keys())[selection-1]
        menu_options[selection_key]

