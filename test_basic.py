"""Basic tests to verify core functionality"""

from sudoku_core import Grid, Cell


def test_cell_creation():
    """Test Cell class initialization"""
    cell = Cell()
    assert cell.value is None
    assert cell.is_given is False
    assert cell.is_conflict is False
    print("✓ Cell creation test passed")


def test_grid_creation():
    """Test Grid class initialization"""
    grid = Grid()
    assert len(grid.cells) == 9
    assert len(grid.cells[0]) == 9
    print("✓ Grid creation test passed")


def test_get_set_cell():
    """Test getting and setting cells"""
    grid = Grid()
    grid.set_cell(0, 0, 5, is_given=True)
    cell = grid.get_cell(0, 0)
    assert cell.value == 5
    assert cell.is_given is True
    print("✓ Get/Set cell test passed")


def test_is_complete():
    """Test is_complete method"""
    grid = Grid()
    assert not grid.is_complete()
    
    # Fill all cells
    for row in range(9):
        for col in range(9):
            grid.set_cell(row, col, 1)
    
    assert grid.is_complete()
    print("✓ Is complete test passed")


def test_is_valid():
    """Test is_valid method"""
    grid = Grid()
    
    # Empty grid should be valid
    assert grid.is_valid()
    
    # Add some valid cells
    grid.set_cell(0, 0, 1)
    grid.set_cell(0, 1, 2)
    grid.set_cell(1, 0, 3)
    assert grid.is_valid()
    
    # Add a duplicate in row 0
    grid.set_cell(0, 2, 1)
    assert not grid.is_valid()
    print("✓ Is valid test passed")


def test_get_conflicts():
    """Test get_conflicts method"""
    grid = Grid()
    
    # No conflicts initially
    assert len(grid.get_conflicts()) == 0
    
    # Add duplicate in row
    grid.set_cell(0, 0, 5)
    grid.set_cell(0, 5, 5)
    conflicts = grid.get_conflicts()
    assert len(conflicts) > 0
    assert (0, 0) in conflicts
    assert (0, 5) in conflicts
    print("✓ Get conflicts test passed")


def test_clear_user_inputs():
    """Test clear_user_inputs method"""
    grid = Grid()
    
    # Add given and user cells
    grid.set_cell(0, 0, 5, is_given=True)
    grid.set_cell(0, 1, 3, is_given=False)
    
    grid.clear_user_inputs()
    
    assert grid.get_cell(0, 0).value == 5  # Given cell preserved
    assert grid.get_cell(0, 1).value is None  # User cell cleared
    print("✓ Clear user inputs test passed")


def test_clone():
    """Test clone method"""
    grid = Grid()
    grid.set_cell(0, 0, 5, is_given=True)
    grid.set_cell(1, 1, 3)
    
    cloned = grid.clone()
    
    assert cloned.get_cell(0, 0).value == 5
    assert cloned.get_cell(0, 0).is_given is True
    assert cloned.get_cell(1, 1).value == 3
    
    # Modify original, clone should be unaffected
    grid.set_cell(0, 0, 9)
    assert cloned.get_cell(0, 0).value == 5
    print("✓ Clone test passed")


if __name__ == "__main__":
    test_cell_creation()
    test_grid_creation()
    test_get_set_cell()
    test_is_complete()
    test_is_valid()
    test_get_conflicts()
    test_clear_user_inputs()
    test_clone()
    print("\n✅ All basic tests passed!")
