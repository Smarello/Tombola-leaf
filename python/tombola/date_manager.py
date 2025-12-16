from datetime import datetime


# SMELL 💩 Inappropriate Intimacy (with Settings)
class DateManager:
    _language = None
    _formatting_pattern = None
    
    @staticmethod
    def set_language(language: str):
        DateManager._language = language
    
    @staticmethod
    def get_date_formatting_pattern() -> str:
        # SMELL 💩 Shotgun Surgery (many changes in different classes to add a new language)
        if DateManager._language == "English":
            DateManager._formatting_pattern = "%m/%d/%Y"
        if DateManager._language == "Neapolitan":
            DateManager._formatting_pattern = "%d/%m/%Y"
        return DateManager._formatting_pattern
    
    @staticmethod
    def get_formatted_date(date: datetime) -> str:
        return date.strftime(DateManager._formatting_pattern)
