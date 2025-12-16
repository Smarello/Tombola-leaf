from datetime import datetime
from tombola.settings import Settings
from tombola.date_manager import DateManager
from tombola.tombola_manager import TombolaManager


not_a_winner = True
settings = Settings()
date_manager = DateManager()


def main():
    global not_a_winner
    
    ### CONFIGURATION ###
    
    # SMELL 💩 Message Chains
    # VIOLATION 🚨 Law of Demeter (LoD)
    language = settings.get_configurations().get_language("ENG")
    # SMELL 💩 Inappropriate Intimacy (Settings with DateManager)
    date_manager.set_language(language)
    settings.set_date_formatting_pattern(date_manager.get_date_formatting_pattern())
    settings.set_last_update(datetime.now())
    print(f"Last settings update: {settings.LastUpdate}")
    
    
    ### EXECUTION ###
    # SMELL 💩 Name not meaningful
    tm = TombolaManager()
    tm.set_language(language)
    
    tm.add("Gennaro Esposito", 3, 0)
    tm.add("Maria Addolorata", 2, 0)
    tm.add("Salvatore Varriale", 6, 0)
    tm.add("Masaniello Russo", 1, 0)
    
    while not_a_winner:
        tm.pick()
        not_a_winner = not tm.is_tombola()
    
    tm.print_results()


if __name__ == "__main__":
    main()
