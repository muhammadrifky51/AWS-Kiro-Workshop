"""Game controller for Sudoku application - manages game state and user interactions"""

from sudoku_core import Grid, PuzzleGenerator, SudokuSolver
from game_view import GameView


class GameController:
    """Manages game state and coordinates between model and view"""
    
    def __init__(self, view):
        """
        Initialize the GameController
        
        Args:
            view: GameView instance for rendering
        """
        self.view = view
        self.grid = None
        self.initial_grid = None
        self.selected_cell = None  # (row, col) of currently selected cell
    
    def start_new_game(self):
        """Generates and displays a new puzzle"""
        # Generate a new puzzle
        self.grid = PuzzleGenerator.generate_puzzle()
        
        # Store the initial state for reset functionality
        self.initial_grid = self.grid.clone()
        
        # Clear any messages
        self.view.clear_message()
        
        # Render the grid
        self.view.render_grid(self.grid)
        
        # Attach event listeners
        self.view.attach_event_listeners(self.on_cell_click)
        
        # Clear selection
        self.selected_cell = None
    
    def on_cell_click(self, row, col):
        """
        Handles cell click events
        
        Args:
            row: Row index (0-8)
            col: Column index (0-8)
        """
        # Set the selected cell
        self.selected_cell = (row, col)
    
    def handle_cell_input(self, row, col, value):
        """
        Processes user input for a cell
        
        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            value: Input value (should be digit 1-9 or None for clearing)
        
        Returns:
            bool: True if input was accepted, False if rejected
        """
        # Get the cell
        cell = self.grid.get_cell(row, col)
        
        if cell is None:
            return False
        
        # Prevent modification of given cells (Requirement 3.3)
        if cell.is_given:
            return False
        
        # Handle cell clearing (Requirement 3.5)
        if value is None:
            cell.value = None
            self.view.update_cell(row, col, cell)
            self.validate_grid()
            return True
        
        # Validate input: only digits 1-9 (Requirement 3.4)
        if not isinstance(value, int) or value < 1 or value > 9:
            return False
        
        # Set the cell value (Requirements 3.1, 3.2)
        cell.value = value
        
        # Update the view
        self.view.update_cell(row, col, cell)
        
        # Perform real-time conflict validation (Requirements 4.1, 4.2, 4.3, 4.4)
        self.validate_grid()
        
        # Check for completion (Requirement 4.5)
        if self.grid.is_complete() and self.grid.is_valid():
            self.view.show_completion_message()
        
        return True

    def handle_key_input(self, key):
        """
        Handles keyboard input for the selected cell
        
        Args:
            key: Key pressed (string)
        
        Returns:
            bool: True if input was handled, False otherwise
        """
        if self.selected_cell is None:
            return False
        
        row, col = self.selected_cell
        
        # Handle number keys 1-9
        if key in '123456789':
            value = int(key)
            return self.handle_cell_input(row, col, value)
        
        # Handle backspace/delete for clearing
        if key in ['Backspace', 'Delete', '0']:
            return self.handle_cell_input(row, col, None)
        
        return False
    
    def validate_grid(self):
        """
        Checks for conflicts and updates view with highlights
        Implements real-time conflict validation (Requirements 4.1, 4.2, 4.3, 4.4)
        """
        # Get all conflicts
        conflicts = self.grid.get_conflicts()
        
        # Update conflict state in cells
        for row in range(9):
            for col in range(9):
                cell = self.grid.get_cell(row, col)
                cell.is_conflict = (row, col) in conflicts
        
        # Update view to show/hide conflict highlights
        if conflicts:
            self.view.highlight_conflicts(conflicts)
        else:
            self.view.clear_highlights()
    
    def reset_puzzle(self):
        """
        Resets to initial puzzle state
        Implements Requirements 6.1, 6.2, 6.3, 6.4
        """
        if self.initial_grid is None:
            return
        
        # Restore the initial grid state
        self.grid = self.initial_grid.clone()
        
        # Clear any messages
        self.view.clear_message()
        
        # Re-render the grid
        self.view.render_grid(self.grid)
        
        # Re-attach event listeners
        self.view.attach_event_listeners(self.on_cell_click)
        
        # Clear selection
        self.selected_cell = None
    
    def auto_solve(self):
        """
        Solves the current puzzle automatically
        Implements Requirements 5.1, 5.2, 5.3, 5.4, 5.5
        """
        # Attempt to solve the puzzle
        solvable, solved_grid = SudokuSolver.solve(self.grid)
        
        if not solvable:
            # Puzzle is unsolvable (Requirement 5.4)
            self.view.show_error_message("No solution exists for the current puzzle state")
            return
        
        # Track which cells were filled by the solver
        solver_filled = []
        for row in range(9):
            for col in range(9):
                if self.grid.get_cell(row, col).value is None:
                    solver_filled.append((row, col))
        
        # Update the grid with the solution
        self.grid = solved_grid
        
        # Clear any messages
        self.view.clear_message()
        
        # Re-render the grid
        self.view.render_grid(self.grid)
        
        # Mark solver-filled cells with distinct styling (Requirement 5.5)
        self.view.mark_solver_filled_cells(solver_filled)
        
        # Re-attach event listeners
        self.view.attach_event_listeners(self.on_cell_click)
        
        # Clear conflicts since solution is valid
        self.view.clear_highlights()
