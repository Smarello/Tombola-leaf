import random
import time
from datetime import datetime
from tombola.board_game_manager import BoardGameManager
from tombola.card_generator import CardGenerator
from tombola.last_number_printer import LastNumberPrinter
from tombola.number_utils import NumberUtils
from tombola.smorfia_helper import SmorfiaHelper
from tombola.winners_db import WinnersDb
from tombola.date_manager import DateManager


# VIOLATION 🚨 Single Responsibility Principle (SRP)
# SMELL 💩 Large Class
# SMELL 💩 Divergent Change (this class changes in different ways for different reasons)
class TombolaManager(BoardGameManager):
    
    def __init__(self):
        super().__init__()
        
        # SMELL 💩 Temporary Field
        self.current_number = None
        
        # VIOLATION 🚨 Encapsulation (extracted)
        # SMELL 💩 Primitive Obsession
        self.extracted = []
        
        # VIOLATION 🚨 Encapsulation (players)
        # SMELL 💩 Primitive Obsession
        self.players = []
        
        # VIOLATION 🚨 Encapsulation (pcards)
        # SMELL 💩 Primitive Obsession
        self.pcards = {}  # Dict of player -> (card_number, set of numbers)
        
        # SMELL 💩 Primitive Obsession
        self._is_tombola = False
        
        # SMELL 💩 Dead Code
        self.and_the_winner_is = None
        
        # VIOLATION 🚨 Dependency Injection (SmorfiaHelper)
        self.smorfia_helper = SmorfiaHelper()
    
    # SMELL 💩 Long Method
    # SMELL 💩 Unused Parameter (tokens)
    def add(self, player: str, cards: int, tokens: int):
        self.players.append(player)
        
        for i in range(cards):
            
            # SMELL 💩 Not-meaningful name (pair)
            # SMELL 💩 Magic Numbers
            pair = (i + 1, CardGenerator.generate(15))
            self.pcards[player] = pair
            
            # SMELL 💩 Primitive Obsession
            iterator = iter(pair[1])
            
            card1 = ""
            # SMELL 💩 Magic Numbers
            card_num = 1
            for num in pair[1]:
                card1 += str(num) + "; "
                # SMELL 💩 Magic Numbers
                if card_num % 5 == 0:
                    card1 = card1[:-2] + " | "
                card_num += 1
            
            # SMELL 💩 Temporary Field
            card = card1
            
            self._print_player_card(player, (i + 1), card)
    
    # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
    def _print_player_card(self, p: str, i: int, card: str):
        if self.language == "English":
            print(f"Player [{p}] card #{i + 1} -> {card}")
        elif self.language == "Neapolitan":
            print(f"'Iucatore [{p}] cartella #{i + 1} -> {card}")
    
    def pick(self) -> int:
        """
        BUG: if you call this method more than 90 times, it goes to an infinite loop...
        """
        
        while True:
            # VIOLATION 🚨 Don't Repeat Yourself (DRY)
            # SMELL 💩 Duplicated code (see CardGenerator)
            random.seed(int(time.time() * 1000))
            # SMELL 💩 Magic Numbers
            self.current_number = random.randint(1, 90)
            if len(self.extracted) == 90:
                break
            if self.current_number not in self.extracted:
                break
        
        self.extracted.append(self.current_number)
        
        # SMELL 💩 Alternative Classes with Different Interfaces (see NumberUtils)
        LastNumberPrinter.print_number(self.current_number, self.language)
        
        # SMELL 💩 Non Testable Dependency (SmorfiaHelper)
        # VIOLATION 🚨 Dependency Injection
        # VIOLATION 🚨 Law of Demeter (LoD)
        self.smorfia_helper.smorfia.get_smorfia(self.current_number, self.language)
        
        self._player_wins()
        
        # SMELL 💩 Temporary Field (a class member used only in this method)
        return self.current_number
    
    # SMELL 💩 Refused Bequest (this subclass uses only some of the methods inherited from its parent)
    def reward(self):
        # There's no rewards for the Tombola game
        pass
    
    # SMELL 💩 Long Method
    def _player_wins(self) -> bool:
        for key, value in self.pcards.items():
            
            # SMELL 💩 Dead Code
            card = ""
            card_num = 1
            
            # SMELL 💩 Comments
            # tombola
            if all(num in self.extracted for num in value[1]):
                self._is_tombola = True
                self.and_the_winner_is = key
                
                # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if self.language == "English":
                    print("--- Bingo! ---")
                elif self.language == "Neapolitan":
                    print("--- Tombola! ---")
                # SMELL 💩 Comments
                # print(f"The winner is: {key}")
                
                # SMELL 💩  START: Duplicated Code (see add() method)
                iterator1 = iter(value[1])
                
                card1 = ""
                card_num1 = 1
                for num in value[1]:
                    card1 += str(num) + "; "
                    if card_num1 % 5 == 0:
                        card1 = card1[:-2] + " | "
                    card_num1 += 1
                # SMELL 💩  END
                
                # SMELL 💩 Comments
                # print(f"With the card: {card1}")
                
                name = key.split()[0]
                last_name = key.split()[1]
                
                # VIOLATION 🚨 Dependency Inversion Principle (DIP)
                # SMELL 💩 Non Testable Dependency (WinnersDb)
                # SMELL 💩 Long Parameter List (saveToDb)
                # SMELL 💩 Data Clumps (identical group of variables)
                # SMELL 💩 Primitive Obsession ("W", means WINNER)
                WinnersDb.save_to_db("W", value, name, last_name, DateManager.get_formatted_date(datetime.now()))
                
                # SMELL 💩 Comments
                # SMELL 💩 this if is useless, it's always true!
                # Save losers
                if self._is_tombola:
                    for key1, value1 in self.pcards.items():
                        # SMELL 💩 Dead Code
                        if key1 == key:
                            continue
                        name1 = key1.split()[0]
                        last_name1 = key1.split()[1]
                        
                        # SMELL 💩 Non Testable Dependency (WinnersDb)
                        # SMELL 💩 Long Parameter List (saveToDb)
                        # SMELL 💩 Data Clumps (identical group of variables)
                        # SMELL 💩 Primitive Obsession ("L", means LOSER)
                        WinnersDb.save_to_db("L", None, name1, last_name1, DateManager.get_formatted_date(datetime.now()))
                
                # SMELL 💩 Comments
                # Save extracted numbers
                WinnersDb.save_game(self.extracted)
        
        return self._is_tombola
    
    def is_tombola(self) -> bool:
        return self._is_tombola
    
    # SMELL 💩 Method used only for tests
    def extracted_numbers(self) -> str:
        self.extracted.sort()
        
        # SMELL 💩 Alternative Classes with Different Interfaces (see LastNumberPrinter)
        NumberUtils.get_total_numbers_extracted(self.extracted, self.language)
        
        numbers = ""
        for number in self.extracted:
            numbers += str(number) + "; "
        
        print(numbers)
        
        return numbers
    
    def print_results(self):
        print(WinnersDb.get_last_game(self.language))
