from abc import ABC, abstractmethod


# SMELL 💩 Non-necessary abstraction (only 1 implementation)
class BoardGameManager(ABC):
    def __init__(self):
        self.language = "English"
    
    @abstractmethod
    def add(self, player: str, cards: int, tokens: int):
        pass
    
    @abstractmethod
    def pick(self) -> int:
        pass
    
    @abstractmethod
    def reward(self):
        pass
    
    # SMELL 💩 Public Setter
    def set_language(self, language: str):
        self.language = language
