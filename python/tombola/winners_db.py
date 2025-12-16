import sys
import traceback
from datetime import datetime
from tombola.exceptions import ExternalDependencyException


class WinnersDb:
    # SMELL 💩 Primitive Obsession (for obsolete data structures, too...)
    _vector = []
    
    @staticmethod
    def save_to_db(result: str, value, name: str, last_name: str, date: str):
        # 🪄 magic trick to simulate a non-testable dependency
        if WinnersDb._is_junit_test():
            raise ExternalDependencyException("You cannot save to DB in while unit testing! You have to get rid of this dependency :)")
        
        # SMELL 💩 Switch Statements
        # SMELL 💩 Magic Strings ("Date: ", "Winner: ", ...)
        # SMELL 💩 Shotgun Surgery (eg. to change "W", "L" labels I need to modify different classes)
        ht = {}
        ht["Date: "] = date
        if result == "W":
            ht["Winner: "] = f"{name} {last_name}"
        elif result == "L":
            ht["Loser: "] = f"{name} {last_name}"
        
        if value is not None:
            ht["Card: "] = value
        
        WinnersDb._vector.append(ht)
        # SMELL 💩 Dead Code
        # print(f"{result}, {value}, {name}, {last_name}, {date}, ")
        # print("Result saved to WinnersDb")
    
    @staticmethod
    def get_last_game(language: str) -> str:
        if WinnersDb._is_junit_test():
            raise ExternalDependencyException("You cannot read from DB in while unit testing! You have to get rid of this dependency :)")
        
        message = ""
        extracted = ""
        date = ""
        result = ""
        card = ""
        extracted_found = False
        winner_found = False
        date_found = False
        
        for ht in WinnersDb._vector:
            # SMELL 💩 Switch Statements
            # SMELL 💩 Magic Strings ("Date: ", "Winner: ", ...)
            if "Extracted: " in ht and not extracted_found:
                # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if language == "English":
                    extracted = f"Extracted: {str(ht['Extracted: '])}"
                if language == "Neapolitan":
                    extracted = f"Nummeri estratt': {str(ht['Extracted: '])}"
                
                message += f"{extracted}\r\n"
                extracted_found = True
        
        for ht in WinnersDb._vector:
            if "Date: " in ht and not date_found:
                # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if language == "English":
                    date = f"Date: {str(ht['Date: '])}"
                if language == "Neapolitan":
                    date = f"Journo: {str(ht['Date: '])}"
                
                message += f"{date}\r\n"
                date_found = True
        
        for ht in WinnersDb._vector:
            if "Winner: " in ht and not winner_found:
                # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if language == "English":
                    result = f"Winner: {str(ht['Winner: '])}"
                if language == "Neapolitan":
                    result = f"O' vincitor: {str(ht['Winner: '])}"
                
                if "Card: " in ht:
                    # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                    if language == "English":
                        card = f"Card: {str(ht['Card: '])}"
                    if language == "Neapolitan":
                        card = f"A' cartell: {str(ht['Card: '])}"
                    
                    message += f"{card}\r\n"
                
                message += f"{result}\r\n"
                winner_found = True
            
            if "Loser: " in ht:
                # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
                if language == "English":
                    result = f"Loser: {str(ht['Loser: '])}"
                if language == "Neapolitan":
                    result = f"Ha perz: {str(ht['Loser: '])}"
                
                message += f"{result}\r\n"
        
        return message
    
    @staticmethod
    def save_game(extracted: list):
        if WinnersDb._is_junit_test():
            raise ExternalDependencyException("You cannot save to DB in while unit testing! You have to get rid of this dependency :)")
        else:
            ht = {}
            ht["Extracted: "] = extracted
            WinnersDb._vector.append(ht)
    
    @staticmethod
    def _is_junit_test() -> bool:
        """
        Just a 🪄 magic trick to simulate a non-testable dependency
        Returns True if the current context is a pytest test
        """
        stack = traceback.extract_stack()
        for frame in stack:
            if 'pytest' in frame.filename or '_pytest' in frame.filename:
                return True
        return False
