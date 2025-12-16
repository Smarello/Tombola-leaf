import random
import time


class CardGenerator:
    
    # SMELL 💩 Speculative Generality (no needs to specify slots: Tombola cards have always 15 slot!)
    @staticmethod
    def generate(slots: int) -> set:
        """
        BUG: this method can generate not formally correct cards
        Each card has 3 rows and 9 columns; every column is a ten (from 1..9, 10..19, etc.).
        It can contain max 3 numbers per column.
        E.g.: a card cannot contain {42,45,46,47}

        |        |       |       |       |       |       |       |       |       |       |
        |--------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
        |        |   1   |   16  |   20  |       |   42  |       |       |       |   83  |
        |        |       |       |       |   38  |   45  |   53  |   62  |   78  |       |
        |        |   9   |       |       |       |   46  |       |   64  |   79  |   90  |
        There's no a 4th row to place this ----> | ~~47~~|

        This behavior is not enforced here.
        """
        
        card_num = set()
        
        # SMELL 💩 Magic Numbers
        while len(card_num) < slots:
            current_number = 1
            
            # SMELL 💩 Duplicated Code (see TombolaManager)
            random.seed(int(time.time() * 1000))
            # BUG: the number 90 will never show...
            current_number = random.randint(1, 89)
            
            if current_number not in card_num:
                card_num.add(current_number)
        
        return card_num
