import pytest
from io import StringIO
import sys
from tombola.tombola_manager import TombolaManager


class TestTombolaManager:
    
    def test_add_method(self):
        # arrange
        tombola_manager = TombolaManager()
        
        # act
        tombola_manager.add("Nando", 1, 0)
        
        # assert
        assert len(tombola_manager.players) == 1
        assert len(tombola_manager.pcards) == 1
    
    def test_pick(self):
        tombola_manager = TombolaManager()
        
        number = tombola_manager.pick()
        
        assert 1 <= number <= 90
    
    def test_pick_all_90_numbers(self):
        tombola_manager = TombolaManager()
        
        for i in range(1, 91):
            number = tombola_manager.pick()
            assert 1 <= number <= 90
        
        tombola_manager.extracted_numbers()
    
    def test_extracted_numbers(self):
        tm = TombolaManager()
        tm.add("player 1", 1, 0)
        tm.pick()
        
        # extract the number from the string
        extracted_str = tm.extracted_numbers().replace(";", "").replace(" ", "")
        expected = int(extracted_str)
        
        # assert that extracted numbers is within 1 and 90 (inclusive)
        assert 1 <= expected <= 90
    
    @pytest.mark.skip(reason="BUG! if you try to pick more than 90 numbers, it goes into infinite loop")
    def test_pick_can_go_over_90(self):
        tombola_manager = TombolaManager()
        
        for i in range(1, 124):
            number = tombola_manager.pick()
            assert 1 <= number <= 90
        
        tombola_manager.extracted_numbers()
    
    @pytest.mark.skip(reason="You cannot test add() method, because of the random card generation...")
    def test_add_player(self):
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        tombola_manager = TombolaManager()
        tombola_manager.add("Nando", 1, 0)
        
        sys.stdout = sys.__stdout__
        
        assert captured_output.getvalue() == "Player [Nando] card #1 -> 65; 67; 8; 9; 12 | 14; 16; 20; 54; 22 | 56; 57; 59; 61; 63 | "
