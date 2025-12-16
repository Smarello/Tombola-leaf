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


class TombolaManager(BoardGameManager):
    
    def __init__(self):
        super().__init__()
        
        self.current_number = None
        
        self.extracted = []
        
        self.players = []
        
        self.pcards = {}  # Dict of player -> (card_number, set of numbers)
        
        self._is_tombola = False
        
        self.and_the_winner_is = None
        
        self.smorfia_helper = SmorfiaHelper()
    
    def add(self, player: str, cards: int, tokens: int):
        self.players.append(player)
        
        for i in range(cards):
            
            pair = (i + 1, CardGenerator.generate(15))
            self.pcards[player] = pair
            
            iterator = iter(pair[1])
            
            card1 = ""
            card_num = 1
            for num in pair[1]:
                card1 += str(num) + "; "
                if card_num % 5 == 0:
                    card1 = card1[:-2] + " | "
                card_num += 1
            
            card = card1
            
            self._print_player_card(player, (i + 1), card)
    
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
            random.seed(int(time.time() * 1000))
            self.current_number = random.randint(1, 90)
            if len(self.extracted) == 90:
                break
            if self.current_number not in self.extracted:
                break
        
        self.extracted.append(self.current_number)
        
        LastNumberPrinter.print_number(self.current_number, self.language)
        
        self.smorfia_helper.smorfia.get_smorfia(self.current_number, self.language)
        
        self._player_wins()
        
        return self.current_number
    
    def reward(self):
        # There's no rewards for the Tombola game
        pass
    
    def _player_wins(self) -> bool:
        for key, value in self.pcards.items():
            
            card = ""
            card_num = 1
            
            # tombola
            if all(num in self.extracted for num in value[1]):
                self._is_tombola = True
                self.and_the_winner_is = key
                
                if self.language == "English":
                    print("--- Bingo! ---")
                elif self.language == "Neapolitan":
                    print("--- Tombola! ---")
                    # print(f"The winner is: {key}")
                
                iterator1 = iter(value[1])
                
                card1 = ""
                card_num1 = 1
                for num in value[1]:
                    card1 += str(num) + "; "
                    if card_num1 % 5 == 0:
                        card1 = card1[:-2] + " | "
                    card_num1 += 1
                
                    # print(f"With the card: {card1}")
                
                name = key.split()[0]
                last_name = key.split()[1]
                
                WinnersDb.save_to_db("W", value, name, last_name, DateManager.get_formatted_date(datetime.now()))
                
                # Save losers
                if self._is_tombola:
                    for key1, value1 in self.pcards.items():
                        if key1 == key:
                            continue
                        name1 = key1.split()[0]
                        last_name1 = key1.split()[1]
                        
                        WinnersDb.save_to_db("L", None, name1, last_name1, DateManager.get_formatted_date(datetime.now()))
                
                    # Save extracted numbers
                WinnersDb.save_game(self.extracted)
        
        return self._is_tombola
    
    def is_tombola(self) -> bool:
        return self._is_tombola
    
    def extracted_numbers(self) -> str:
        self.extracted.sort()
        
        NumberUtils.get_total_numbers_extracted(self.extracted, self.language)
        
        numbers = ""
        for number in self.extracted:
            numbers += str(number) + "; "
        
        print(numbers)
        
        return numbers
    
    def print_results(self):
        print(WinnersDb.get_last_game(self.language))
