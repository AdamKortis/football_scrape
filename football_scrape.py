# Football Scrape Main Engine

# Author: Adam Kortis

# import relative modules

from modules.main_engine import MainEngine

def main() -> None:
    main_engine = MainEngine()
    main_engine.display_menu(main_engine.main_menu)

if __name__ == '__main__':
    main()