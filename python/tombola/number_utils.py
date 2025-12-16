# SMELL 💩 Lazy Class (this class does a very small job)
# SMELL 💩 Alternative Classes with Different Interfaces (very similar to LastNumberPrinter)
class NumberUtils:
    @staticmethod
    def get_total_numbers_extracted(extracted: list, language: str):
        # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
        if language == "English":
            print(f"Numbers extracted till now: {len(extracted)}")
        if language == "Neapolitan":
            print(f"Nummeri ca' so usciti: {len(extracted)}")
