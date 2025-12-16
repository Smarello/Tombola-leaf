# SMELL 💩 Data Class
class Smorfia:
    def __init__(self):
        # SMELL 💩 Primitive Obsession
        self.smorfia = []  # List of tuples (number, dict of language->wayOfSaying)
    
    def set_smorfia(self, number: int, language: str, way_of_saying: str):
        ht = {language: way_of_saying}
        pair = (number, ht)
        self.smorfia.append(pair)
    
    def get_smorfia(self, current_number: int, language: str):
        for pair in self.smorfia:
            if pair[0] == current_number:
                ht = pair[1]
                if language in ht:
                    print(ht[language])
