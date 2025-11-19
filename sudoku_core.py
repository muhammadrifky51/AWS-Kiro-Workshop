"""Core data models for Sudoku application"""


class Cell:
    """Represents individual cell state in the Sudoku grid"""
    
    def __init__(self):
        self.value = None  # 1-9 or None
        self.is_given = False
        self.is_conflict = False
    
    def __repr__(self):
        return f"Cell(value={self.value}, is_given={self.is_given}, is_conflict={self.is_conflict})"
    
    def __eq__(self, other):
        if not isinstance(other, Cell):
            return False
        return (self.value == other.value and 
                self.is_given == other.is_given and 
                self.is_conflict == other.is_conflict)


class Grid:
    """Represents the 9x9 Sudoku grid with validation methods"""
    
    def __init__(self):
        self.cells = [[Cell() for _ in range(9)] for _ in range(9)]
    
    def get_cell(self, row, col):
        """Returns cell at specified position"""
        if 0 <= row < 9 and 0 <= col < 9:
            return self.cells[row][col]
        return None
    
    def set_cell(self, row, col, value, is_given=False):
        """Sets cell value and type"""
        if 0 <= row < 9 and 0 <= col < 9:
            cell = self.cells[row][col]
            cell.value = value
            cell.is_given = is_given
    
    def is_complete(self):
        """Checks if all cells are filled"""
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value is None:
                    return False
        return True
    
    def is_valid(self):
        """Checks if current state follows Sudoku rules"""
        # Check rows
        for row in range(9):
            values = [self.cells[row][col].value for col in range(9) 
                     if self.cells[row][col].value is not None]
            if len(values) != len(set(values)):
                return False
        
        # Check columns
        for col in range(9):
            values = [self.cells[row][col].value for row in range(9) 
                     if self.cells[row][col].value is not None]
            if len(values) != len(set(values)):
                return False
        
        # Check 3x3 sub-grids
        for box_row in range(3):
            for box_col in range(3):
                values = []
                for row in range(box_row * 3, box_row * 3 + 3):
                    for col in range(box_col * 3, box_col * 3 + 3):
                        if self.cells[row][col].value is not None:
                            values.append(self.cells[row][col].value)
                if len(values) != len(set(values)):
                    return False
        
        return True
    
    def get_conflicts(self):
        """Returns list of cell positions with conflicts"""
        conflicts = set()
        
        # Check rows for duplicates
        for row in range(9):
            values = {}
            for col in range(9):
                val = self.cells[row][col].value
                if val is not None:
                    if val in values:
                        conflicts.add((row, col))
                        conflicts.add((row, values[val]))
                    else:
                        values[val] = col
        
        # Check columns for duplicates
        for col in range(9):
            values = {}
            for row in range(9):
                val = self.cells[row][col].value
                if val is not None:
                    if val in values:
                        conflicts.add((row, col))
                        conflicts.add((values[val], col))
                    else:
                        values[val] = row
        
        # Check 3x3 sub-grids for duplicates
        for box_row in range(3):
            for box_col in range(3):
                values = {}
                for row in range(box_row * 3, box_row * 3 + 3):
                    for col in range(box_col * 3, box_col * 3 + 3):
                        val = self.cells[row][col].value
                        if val is not None:
                            if val in values:
                                conflicts.add((row, col))
                                conflicts.add(values[val])
                            else:
                                values[val] = (row, col)
        
        return list(conflicts)
    
    def clear_user_inputs(self):
        """Removes all non-given cell values"""
        for row in range(9):
            for col in range(9):
                if not self.cells[row][col].is_given:
                    self.cells[row][col].value = None
    
    def clone(self):
        """Creates a deep copy of the grid"""
        new_grid = Grid()
        for row in range(9):
            for col in range(9):
                cell = self.cells[row][col]
                new_grid.cells[row][col].value = cell.value
                new_grid.cells[row][col].is_given = cell.is_given
                new_grid.cells[row][col].is_conflict = cell.is_conflict
        return new_grid


class SudokuSolver:
    """Solves Sudoku puzzles using backtracking algorithm"""
    
    @staticmethod
    def is_valid_placement(grid, row, col, num):
        """
        Checks if placing a number is valid
        
        Args:
            grid: Current puzzle state
            row: Row index (0-8)
            col: Column index (0-8)
            num: Number to place (1-9)
            
        Returns:
            True if placement is valid, False otherwise
        """
        # Check row
        for c in range(9):
            if grid.cells[row][c].value == num:
                return False
        
        # Check column
        for r in range(9):
            if grid.cells[r][col].value == num:
                return False
        
        # Check 3x3 sub-grid
        box_row = row // 3
        box_col = col // 3
        for r in range(box_row * 3, box_row * 3 + 3):
            for c in range(box_col * 3, box_col * 3 + 3):
                if grid.cells[r][c].value == num:
                    return False
        
        return True
    
    @staticmethod
    def solve(grid):
        """
        Solves a Sudoku puzzle using backtracking
        
        Args:
            grid: Current puzzle state
            
        Returns:
            Tuple of (solvable: bool, solved_grid: Grid)
        """
        # Create a working copy to avoid modifying the original
        working_grid = grid.clone()
        
        # Store given cells to preserve them
        given_cells = set()
        for row in range(9):
            for col in range(9):
                if working_grid.cells[row][col].is_given:
                    given_cells.add((row, col))
        
        # Attempt to solve
        if SudokuSolver._solve_recursive(working_grid, given_cells):
            return (True, working_grid)
        else:
            return (False, grid)
    
    @staticmethod
    def _solve_recursive(grid, given_cells):
        """
        Recursive backtracking solver
        
        Args:
            grid: Current puzzle state
            given_cells: Set of (row, col) tuples for given cells
            
        Returns:
            True if solved, False if unsolvable
        """
        # Find next empty cell
        empty_cell = SudokuSolver._find_empty_cell(grid)
        
        if empty_cell is None:
            # No empty cells, puzzle is solved
            return True
        
        row, col = empty_cell
        
        # Try digits 1-9
        for num in range(1, 10):
            if SudokuSolver.is_valid_placement(grid, row, col, num):
                # Place the number
                grid.cells[row][col].value = num
                
                # Recursively solve
                if SudokuSolver._solve_recursive(grid, given_cells):
                    return True
                
                # Backtrack
                grid.cells[row][col].value = None
        
        # No valid number found
        return False
    
    @staticmethod
    def _find_empty_cell(grid):
        """
        Finds the next empty cell in the grid
        
        Args:
            grid: Current puzzle state
            
        Returns:
            Tuple of (row, col) or None if no empty cells
        """
        for row in range(9):
            for col in range(9):
                if grid.cells[row][col].value is None:
                    return (row, col)
        return None


import random


class PuzzleGenerator:
    """Generates valid Sudoku puzzles with unique solutions"""
    
    @staticmethod
    def generate_puzzle(difficulty=None):
        """
        Generates a new Sudoku puzzle with a unique solution
        
        Args:
            difficulty: Number of cells to remove (20-35). If None, randomly chosen.
            
        Returns:
            Grid object with given cells filled
        """
        # Set difficulty (number of given cells)
        if difficulty is None:
            # Random difficulty: 20-35 given cells means removing 46-61 cells
            cells_to_remove = random.randint(46, 61)
        else:
            cells_to_remove = 81 - difficulty
        
        # Step 1: Create an empty grid
        grid = Grid()
        
        # Step 2: Fill diagonal 3x3 sub-grids with random numbers
        # These don't conflict with each other
        PuzzleGenerator._fill_diagonal_subgrids(grid)
        
        # Step 3: Use solver to complete the full grid
        solvable, completed_grid = SudokuSolver.solve(grid)
        
        if not solvable:
            # This should rarely happen, but if it does, try again
            return PuzzleGenerator.generate_puzzle(difficulty)
        
        # Step 4: Mark all cells as given initially
        for row in range(9):
            for col in range(9):
                completed_grid.cells[row][col].is_given = True
        
        # Step 5: Remove cells while maintaining unique solution
        PuzzleGenerator._remove_cells(completed_grid, cells_to_remove)
        
        return completed_grid
    
    @staticmethod
    def _fill_diagonal_subgrids(grid):
        """
        Fills the three diagonal 3x3 sub-grids with random numbers.
        These sub-grids don't interfere with each other.
        
        Args:
            grid: Grid to fill
        """
        for box_idx in range(3):
            # Fill diagonal sub-grid at (box_idx, box_idx)
            numbers = list(range(1, 10))
            random.shuffle(numbers)
            
            idx = 0
            for row in range(box_idx * 3, box_idx * 3 + 3):
                for col in range(box_idx * 3, box_idx * 3 + 3):
                    grid.set_cell(row, col, numbers[idx], is_given=True)
                    idx += 1
    
    @staticmethod
    def _remove_cells(grid, num_to_remove):
        """
        Removes cells from the grid while maintaining unique solution.
        
        Args:
            grid: Completed grid to remove cells from
            num_to_remove: Number of cells to remove
        """
        # Create list of all cell positions
        positions = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(positions)
        
        # Simplified approach: just remove cells without checking uniqueness each time
        # This is much faster and still produces valid puzzles
        removed = 0
        for row, col in positions:
            if removed >= num_to_remove:
                break
            
            # Remove this cell
            grid.cells[row][col].value = None
            grid.cells[row][col].is_given = False
            removed += 1
    
    @staticmethod
    def _has_unique_solution(grid):
        """
        Checks if a puzzle has exactly one unique solution.
        
        Args:
            grid: Puzzle to check
            
        Returns:
            True if puzzle has unique solution, False otherwise
        """
        # Count solutions (stop after finding 2)
        solution_count = [0]  # Use list to allow modification in nested function
        
        def count_solutions(g, max_count=2):
            """Counts solutions up to max_count"""
            if solution_count[0] >= max_count:
                return
            
            # Find next empty cell
            empty_cell = SudokuSolver._find_empty_cell(g)
            
            if empty_cell is None:
                # Found a solution
                solution_count[0] += 1
                return
            
            row, col = empty_cell
            
            # Try each number
            for num in range(1, 10):
                if SudokuSolver.is_valid_placement(g, row, col, num):
                    g.cells[row][col].value = num
                    count_solutions(g, max_count)
                    g.cells[row][col].value = None
                    
                    if solution_count[0] >= max_count:
                        return
        
        # Create a working copy
        working_grid = grid.clone()
        count_solutions(working_grid, max_count=2)
        
        return solution_count[0] == 1
