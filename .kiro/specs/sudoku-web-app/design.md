# Design Document: Web-Based Sudoku Application

## Overview

The Sudoku application is a client-side web application built with HTML, CSS, and JavaScript (or Python compiled to WebAssembly). The application provides a complete Sudoku gaming experience including puzzle generation, interactive gameplay, input validation, and an automatic solver. The design emphasizes simplicity, requiring no backend infrastructure while maintaining robust functionality.

## Architecture

The application follows a Model-View-Controller (MVC) pattern adapted for client-side web development:

- **Model Layer**: Manages puzzle state, game logic, and solving algorithms
- **View Layer**: Handles DOM manipulation and visual presentation
- **Controller Layer**: Processes user interactions and coordinates between model and view

### Technology Stack

- **Primary Language**: Python (compiled to JavaScript via Brython or Transcrypt for web deployment)
- **Alternative**: Pure JavaScript/TypeScript for simpler deployment
- **Markup**: HTML5 for structure
- **Styling**: CSS3 for presentation
- **No Dependencies**: Self-contained application with no external libraries required

## Components and Interfaces

### 1. Puzzle Generator

**Responsibility**: Creates valid Sudoku puzzles with unique solutions

**Interface**:
```python
class PuzzleGenerator:
    def generate_puzzle(difficulty: int) -> Grid:
        """
        Generates a new Sudoku puzzle
        
        Args:
            difficulty: Number of cells to remove (20-35)
            
        Returns:
            Grid object with given cells filled
        """
        pass
```

**Algorithm**: 
1. Generate a complete valid Sudoku solution using backtracking
2. Randomly remove cells while ensuring unique solution
3. Verify puzzle has exactly one solution

### 2. Sudoku Solver

**Responsibility**: Solves Sudoku puzzles using backtracking algorithm

**Interface**:
```python
class SudokuSolver:
    def solve(grid: Grid) -> tuple[bool, Grid]:
        """
        Solves a Sudoku puzzle
        
        Args:
            grid: Current puzzle state
            
        Returns:
            Tuple of (solvable: bool, solved_grid: Grid)
        """
        pass
    
    def is_valid_placement(grid: Grid, row: int, col: int, num: int) -> bool:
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
        pass
```

### 3. Grid Model

**Responsibility**: Represents puzzle state and provides validation

**Interface**:
```python
class Grid:
    def __init__(self):
        self.cells: list[list[Cell]] = [[Cell() for _ in range(9)] for _ in range(9)]
    
    def get_cell(row: int, col: int) -> Cell:
        """Returns cell at specified position"""
        pass
    
    def set_cell(row: int, col: int, value: int, is_given: bool):
        """Sets cell value and type"""
        pass
    
    def is_complete(self) -> bool:
        """Checks if all cells are filled"""
        pass
    
    def is_valid(self) -> bool:
        """Checks if current state follows Sudoku rules"""
        pass
    
    def get_conflicts(self) -> list[tuple[int, int]]:
        """Returns list of cell positions with conflicts"""
        pass
    
    def clear_user_inputs(self):
        """Removes all non-given cell values"""
        pass
    
    def clone(self) -> Grid:
        """Creates a deep copy of the grid"""
        pass
```

### 4. Cell Model

**Responsibility**: Represents individual cell state

**Interface**:
```python
class Cell:
    def __init__(self):
        self.value: int | None = None  # 1-9 or None
        self.is_given: bool = False
        self.is_conflict: bool = False
```

### 5. Game Controller

**Responsibility**: Manages game state and user interactions

**Interface**:
```python
class GameController:
    def __init__(self, view: GameView):
        self.grid: Grid = None
        self.initial_grid: Grid = None
        self.view: GameView = view
    
    def start_new_game(self):
        """Generates and displays a new puzzle"""
        pass
    
    def handle_cell_input(row: int, col: int, value: int):
        """Processes user input for a cell"""
        pass
    
    def auto_solve(self):
        """Solves the current puzzle automatically"""
        pass
    
    def reset_puzzle(self):
        """Resets to initial puzzle state"""
        pass
    
    def validate_grid(self):
        """Checks for conflicts and updates view"""
        pass
```

### 6. Game View

**Responsibility**: Renders UI and captures user interactions

**Interface**:
```python
class GameView:
    def render_grid(grid: Grid):
        """Renders the complete grid to DOM"""
        pass
    
    def update_cell(row: int, col: int, cell: Cell):
        """Updates a single cell in the DOM"""
        pass
    
    def highlight_conflicts(conflicts: list[tuple[int, int]]):
        """Highlights cells with conflicts"""
        pass
    
    def clear_highlights(self):
        """Removes all conflict highlights"""
        pass
    
    def show_completion_message(self):
        """Displays success message"""
        pass
    
    def show_error_message(message: str):
        """Displays error message"""
        pass
    
    def attach_event_listeners(self):
        """Attaches click and input handlers"""
        pass
```

## Data Models

### Grid Structure

```
Grid (9x9 matrix)
├── Cell[0][0] to Cell[0][8]  (Row 0)
├── Cell[1][0] to Cell[1][8]  (Row 1)
├── ...
└── Cell[8][0] to Cell[8][8]  (Row 8)

Each Cell contains:
- value: int | None
- is_given: bool
- is_conflict: bool
```

### State Management

The application maintains three grid states:
1. **Initial Grid**: The generated puzzle with given cells (immutable after generation)
2. **Current Grid**: The active game state with user inputs
3. **Solution Grid**: Computed solution (temporary, used during auto-solve)

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Valid puzzle generation with unique solution

*For any* generated puzzle, the puzzle SHALL have exactly one unique solution and contain between 20 and 35 given cells
**Validates: Requirements 2.1, 2.2**

### Property 2: Sudoku rules preservation in generation

*For any* generated puzzle, all given cells SHALL satisfy Sudoku rules (no duplicates in rows, columns, or 3x3 sub-grids)
**Validates: Requirements 2.3**

### Property 3: Puzzle uniqueness on generation

*For any* two consecutively generated puzzles, they SHALL not be identical
**Validates: Requirements 2.4**

### Property 4: User input acceptance for empty cells

*For any* empty cell and any digit from 1 to 9, the application SHALL accept and display the input in that cell
**Validates: Requirements 3.1, 3.2**

### Property 5: Given cell immutability

*For any* given cell, user attempts to modify it SHALL be rejected and the cell value SHALL remain unchanged
**Validates: Requirements 3.3**

### Property 6: Invalid input rejection

*For any* input that is not a digit from 1 to 9, the application SHALL reject the input and the cell state SHALL remain unchanged
**Validates: Requirements 3.4**

### Property 7: Cell clearing restores empty state

*For any* user-entered cell, clearing the cell SHALL remove the number and restore the empty state
**Validates: Requirements 3.5**

### Property 8: Comprehensive conflict detection

*For any* grid state where duplicate non-zero values exist in any row, column, or 3x3 sub-grid, the application SHALL identify and highlight all conflicting cells
**Validates: Requirements 4.1, 4.2, 4.3**

### Property 9: Conflict resolution removes highlights

*For any* grid state where all conflicts are resolved, the application SHALL remove all conflict highlights
**Validates: Requirements 4.4**

### Property 10: Completion detection

*For any* grid that is completely filled with valid numbers (no conflicts), the application SHALL indicate successful puzzle completion
**Validates: Requirements 4.5**

### Property 11: Solver correctness and completeness

*For any* solvable puzzle, the auto-solve feature SHALL produce a complete grid where every row, column, and 3x3 sub-grid contains the digits 1-9 exactly once
**Validates: Requirements 5.1, 5.2**

### Property 12: Solver preservation of given cells

*For any* puzzle with given cells, the auto-solve feature SHALL not modify any given cell values
**Validates: Requirements 5.3**

### Property 13: Unsolvable puzzle detection

*For any* puzzle state that has no valid solution, the auto-solve feature SHALL detect the unsolvable condition and notify the user
**Validates: Requirements 5.4**

### Property 14: Reset restores initial state

*For any* puzzle state with user inputs and conflicts, the reset function SHALL remove all user-entered numbers, preserve all given cells with their original values, and clear all conflict highlights
**Validates: Requirements 6.1, 6.2, 6.3, 6.4**

### Property 15: New puzzle clears all previous state

*For any* active game with user inputs or solver results, generating a new puzzle SHALL clear all previous state and display a fresh valid puzzle
**Validates: Requirements 7.1, 7.2, 7.3**

### Property 16: Puzzle generation performance

*For any* puzzle generation request, the generation SHALL complete within 2 seconds
**Validates: Requirements 7.4**

## Error Handling

### Input Validation Errors
- **Invalid Character Input**: Silently reject and maintain current state
- **Modification of Given Cell**: Prevent action, optionally show brief visual feedback

### Solver Errors
- **Unsolvable Puzzle**: Display clear message "No solution exists for the current puzzle state"
- **Solver Timeout**: If solver exceeds 5 seconds, abort and notify user

### Generation Errors
- **Generation Failure**: Retry up to 3 times, then display error message
- **Browser Compatibility**: Detect unsupported features and show compatibility message

### User Feedback
- Use non-intrusive visual feedback (color changes, brief animations)
- Avoid blocking alerts except for critical errors
- Provide clear, actionable error messages

## Testing Strategy

### Unit Testing

The application will use Python's `unittest` framework for unit testing:

**Core Logic Tests**:
- Test `SudokuSolver.is_valid_placement()` with various valid and invalid placements
- Test `Grid.is_complete()` with complete and incomplete grids
- Test `Grid.get_conflicts()` with various conflict scenarios
- Test `Cell` state management

**Edge Cases**:
- Empty grid handling
- Fully filled grid validation
- Single empty cell scenarios
- Grids with no solution

### Property-Based Testing

The application will use `Hypothesis` for property-based testing:

**Configuration**:
- Minimum 100 iterations per property test
- Custom generators for valid Sudoku grids, partial grids, and cell positions

**Property Test Implementation**:
- Each property-based test MUST include a comment tag: `# Feature: sudoku-web-app, Property {N}: {property description}`
- Each correctness property listed above MUST be implemented as a single property-based test
- Tests will generate random valid grids, partial grids, and user inputs to verify properties hold universally

**Test Organization**:
- Property tests in `test_properties.py`
- Unit tests in `test_units.py`
- Test utilities and generators in `test_generators.py`

### Integration Testing

- Test complete user workflows (generate → input → validate → solve)
- Test state transitions (new game → reset → new game)
- Test UI interactions with simulated DOM events

### Manual Testing Checklist

- Visual appearance across different browsers
- Responsive behavior on different screen sizes
- Performance with rapid user inputs
- Accessibility with keyboard navigation

## Implementation Notes

### Puzzle Generation Algorithm

1. **Fill Diagonal Sub-grids**: Start by filling the three diagonal 3x3 sub-grids with random valid numbers (these don't conflict with each other)
2. **Complete Grid**: Use backtracking to fill remaining cells
3. **Remove Cells**: Randomly remove cells one at a time, checking that solution remains unique
4. **Difficulty Adjustment**: Control difficulty by number of removed cells (20-35 range)

### Solver Algorithm

Use backtracking with constraint propagation:
1. Find next empty cell
2. Try digits 1-9 in that cell
3. Check if placement is valid
4. Recursively solve remaining grid
5. Backtrack if no valid digit found

### Performance Considerations

- **Solver Optimization**: Implement "most constrained cell first" heuristic
- **Validation Caching**: Cache conflict checks to avoid redundant computation
- **DOM Updates**: Batch DOM updates to minimize reflows
- **Grid Cloning**: Use efficient deep copy for grid state management

### Browser Compatibility

- Use standard ES6+ JavaScript features (or transpile if using Python)
- Avoid experimental CSS features
- Test on Chrome, Firefox, Safari, and Edge
- Provide graceful degradation for older browsers

## Deployment

The application will be deployed as a single HTML file with embedded CSS and JavaScript:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Sudoku</title>
    <style>/* Embedded CSS */</style>
</head>
<body>
    <div id="app"><!-- Sudoku UI --></div>
    <script>/* Embedded JavaScript */</script>
</body>
</html>
```

This approach ensures:
- No build process required
- No server dependencies
- Easy distribution (single file)
- Immediate execution in any modern browser
