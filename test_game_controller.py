"""Tests for GameController"""

import unittest
from unittest.mock import Mock, MagicMock
from game_controller import GameController
from sudoku_core import Grid, Cell


class TestGameController(unittest.TestCase):
    """Test cases for GameController functionality"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.mock_view = Mock()
        self.controller = GameController(self.mock_view)
    
    def test_start_new_game_generates_puzzle(self):
        """Test that start_new_game generates and displays a puzzle"""
        self.controller.start_new_game()
        
        # Verify grid was created
        self.assertIsNotNone(self.controller.grid)
        self.assertIsNotNone(self.controller.initial_grid)
        
        # Verify view methods were called
        self.mock_view.clear_message.assert_called_once()
        self.mock_view.render_grid.assert_called_once()
        self.mock_view.attach_event_listeners.assert_called_once()
    
    def test_handle_cell_input_accepts_valid_digit(self):
        """Test that valid digits 1-9 are accepted for empty cells"""
        # Create a simple grid with an empty cell
        self.controller.grid = Grid()
        self.controller.grid.set_cell(0, 0, None, is_given=False)
        
        # Try to input a valid digit
        result = self.controller.handle_cell_input(0, 0, 5)
        
        # Verify input was accepted
        self.assertTrue(result)
        self.assertEqual(self.controller.grid.get_cell(0, 0).value, 5)
    
    def test_handle_cell_input_rejects_modification_of_given_cells(self):
        """Test that given cells cannot be modified"""
        # Create a grid with a given cell
        self.controller.grid = Grid()
        self.controller.grid.set_cell(0, 0, 5, is_given=True)
        
        # Try to modify the given cell
        result = self.controller.handle_cell_input(0, 0, 7)
        
        # Verify input was rejected
        self.assertFalse(result)
        self.assertEqual(self.controller.grid.get_cell(0, 0).value, 5)
    
    def test_handle_cell_input_rejects_invalid_values(self):
        """Test that invalid inputs are rejected"""
        # Create a grid with an empty cell
        self.controller.grid = Grid()
        self.controller.grid.set_cell(0, 0, None, is_given=False)
        
        # Try invalid inputs
        self.assertFalse(self.controller.handle_cell_input(0, 0, 0))
        self.assertFalse(self.controller.handle_cell_input(0, 0, 10))
        self.assertFalse(self.controller.handle_cell_input(0, 0, -1))
        self.assertFalse(self.controller.handle_cell_input(0, 0, 'a'))
        
        # Verify cell remains empty
        self.assertIsNone(self.controller.grid.get_cell(0, 0).value)
    
    def test_handle_cell_input_clears_cell(self):
        """Test that cells can be cleared"""
        # Create a grid with a user-entered value
        self.controller.grid = Grid()
        self.controller.grid.set_cell(0, 0, 5, is_given=False)
        
        # Clear the cell
        result = self.controller.handle_cell_input(0, 0, None)
        
        # Verify cell was cleared
        self.assertTrue(result)
        self.assertIsNone(self.controller.grid.get_cell(0, 0).value)
    
    def test_validate_grid_detects_conflicts(self):
        """Test that conflicts are detected and highlighted"""
        # Create a grid with a conflict (duplicate in row)
        self.controller.grid = Grid()
        self.controller.grid.set_cell(0, 0, 5, is_given=False)
        self.controller.grid.set_cell(0, 1, 5, is_given=False)
        
        # Validate the grid
        self.controller.validate_grid()
        
        # Verify conflicts were detected
        self.assertTrue(self.controller.grid.get_cell(0, 0).is_conflict)
        self.assertTrue(self.controller.grid.get_cell(0, 1).is_conflict)
        self.mock_view.highlight_conflicts.assert_called()
    
    def test_validate_grid_clears_highlights_when_no_conflicts(self):
        """Test that highlights are cleared when conflicts are resolved"""
        # Create a valid grid
        self.controller.grid = Grid()
        self.controller.grid.set_cell(0, 0, 5, is_given=False)
        self.controller.grid.set_cell(0, 1, 6, is_given=False)
        
        # Validate the grid
        self.controller.validate_grid()
        
        # Verify highlights were cleared
        self.mock_view.clear_highlights.assert_called()
    
    def test_reset_puzzle_restores_initial_state(self):
        """Test that reset restores the initial puzzle state"""
        # Start a new game
        self.controller.start_new_game()
        initial_state = self.controller.initial_grid.clone()
        
        # Make some changes
        for row in range(9):
            for col in range(9):
                cell = self.controller.grid.get_cell(row, col)
                if not cell.is_given and cell.value is None:
                    self.controller.handle_cell_input(row, col, 5)
                    break
            else:
                continue
            break
        
        # Reset the puzzle
        self.controller.reset_puzzle()
        
        # Verify state was restored
        for row in range(9):
            for col in range(9):
                initial_cell = initial_state.get_cell(row, col)
                current_cell = self.controller.grid.get_cell(row, col)
                self.assertEqual(initial_cell.value, current_cell.value)
                self.assertEqual(initial_cell.is_given, current_cell.is_given)
    
    def test_completion_detection(self):
        """Test that completion is detected when grid is filled correctly"""
        # Create a completed valid grid
        self.controller.grid = Grid()
        
        # Fill with a valid solution (simple pattern)
        solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]
        
        for row in range(9):
            for col in range(9):
                self.controller.grid.set_cell(row, col, solution[row][col], is_given=False)
        
        # Input the last cell
        self.controller.handle_cell_input(8, 8, 9)
        
        # Verify completion message was shown
        self.mock_view.show_completion_message.assert_called()


if __name__ == '__main__':
    unittest.main()
