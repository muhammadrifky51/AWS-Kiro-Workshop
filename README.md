# Sudoku Web Application

A web-based Sudoku game with puzzle generation, solving, and interactive gameplay.

## Project Structure

- `sudoku.html` - Main HTML file with embedded CSS and Python (via Brython)
- `sudoku_core.py` - Core data models (Cell and Grid classes)
- `test_properties.py` - Property-based tests using Hypothesis
- `test_basic.py` - Basic unit tests for core functionality

## Implemented Features (Task 1)

### Core Data Models

#### Cell Class
- Represents individual cell state in the Sudoku grid
- Properties:
  - `value`: Integer 1-9 or None
  - `is_given`: Boolean indicating if cell is pre-filled
  - `is_conflict`: Boolean indicating if cell has a conflict

#### Grid Class
- Represents the 9x9 Sudoku grid
- Methods:
  - `get_cell(row, col)`: Returns cell at specified position
  - `set_cell(row, col, value, is_given)`: Sets cell value and type
  - `is_complete()`: Checks if all cells are filled
  - `is_valid()`: Checks if current state follows Sudoku rules
  - `get_conflicts()`: Returns list of cell positions with conflicts
  - `clear_user_inputs()`: Removes all non-given cell values
  - `clone()`: Creates a deep copy of the grid

### Validation Logic

The Grid class implements comprehensive validation:
- **Row validation**: Checks for duplicate values in each row
- **Column validation**: Checks for duplicate values in each column
- **Sub-grid validation**: Checks for duplicate values in each 3x3 sub-grid

### Property-Based Testing

Implemented Property 2: **Sudoku rules preservation in generation**
- Validates that generated grids with given cells satisfy all Sudoku rules
- Uses Hypothesis for property-based testing with 100 iterations
- Verifies no duplicates in rows, columns, or 3x3 sub-grids

## Running Tests

### Install Dependencies
```bash
pip install hypothesis pytest
```

### Run Property Tests
```bash
python -m pytest test_properties.py -v
```

### Run Basic Tests
```bash
python test_basic.py
```

## Next Steps

The following tasks remain to be implemented:
- Task 2: Sudoku validation logic (conflict detection)
- Task 3: Backtracking solver
- Task 4: Puzzle generator
- Task 5: Game view and UI rendering
- Task 6: Game controller and user input handling
- Tasks 7-12: Additional features and optimization

## Requirements Validated

- ✅ Requirement 1.1: Display 9x9 grid (HTML structure created)
- ✅ Requirement 1.2: Visual distinction of sub-grids (CSS implemented)
- ✅ Requirement 2.3: Generated puzzles follow Sudoku rules (Property test)
