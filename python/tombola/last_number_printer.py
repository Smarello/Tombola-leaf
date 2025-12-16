# SMELL 💩 Lazy Class (this class does a very small job)
# SMELL 💩 Alternative Classes with Different Interfaces (very similar to NumberUtils)
class LastNumberPrinter:
    @staticmethod
    def print_number(current_number: int, language: str):
        # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
        if language == "English":
            # SMELL 💩 Typo
            print(f"Number estracted: {current_number}")
        if language == "Neapolitan":
            print(f"Nummero: {current_number}")
