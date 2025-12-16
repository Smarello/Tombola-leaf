import pytest
from tombola.card_generator import CardGenerator


class TestCardGenerator:
    
    def test_generate(self):
        card = CardGenerator.generate(15)
        
        assert len(card) == 15
