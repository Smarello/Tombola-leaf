from datetime import datetime
from tombola.configurations import Configurations


class Settings:
    _configurations = Configurations()
    _date_formatting = None
    
    def __init__(self):
        self.LastUpdate = None
    
    @staticmethod
    def get_configurations():
        return Settings._configurations
    
    # SMELL 💩 Inappropriate Intimacy (with DateManager)
    @staticmethod
    def set_date_formatting_pattern(date_formatting: str):
        Settings._date_formatting = date_formatting
    
    def set_last_update(self, now: datetime):
        self.LastUpdate = now.strftime(Settings._date_formatting)
