"""Tests for GameView class"""

from game_view import GameView
from sudoku_core import Grid, Cell


def test_game_view_initialization():
    """Test GameView initialization"""
    view = GameView()
    assert view.grid_container_id == 'grid'
    assert view.cell_elements == {}
    assert view.message_element_id == 'message'
    print("✓ GameView initialization test passed")


def test_game_view_custom_container():
    """Test GameView with custom container ID"""
    view = GameView(grid_container_id='custom-grid')
    assert view.grid_container_id == 'custom-grid'
    print("✓ GameView custom container test passed")


def test_game_view_methods_exist():
    """Test that all required methods exist"""
    view = GameView()
    
    # Check all required methods exist
    assert hasattr(view, 'render_grid')
    assert hasattr(view, 'update_cell')
    assert hasattr(view, 'highlight_conflicts')
    assert hasattr(view, 'clear_highlights')
    assert hasattr(view, 'show_completion_message')
    assert hasattr(view, 'show_error_message')
    assert hasattr(view, 'attach_event_listeners')
    assert hasattr(view, 'clear_message')
    assert hasattr(view, 'mark_solver_filled_cells')
    
    print("✓ GameView methods exist test passed")


def test_game_view_non_browser_context():
    """Test that GameView methods don't crash in non-browser context"""
    view = GameView()
    grid = Grid()
    
    # Fill some cells
    grid.set_cell(0, 0, 5, is_given=True)
    grid.set_cell(1, 1, 3)
    
    # These should not crash even though we're not in a browser
    view.render_grid(grid)
    view.update_cell(0, 0, grid.get_cell(0, 0))
    view.highlight_conflicts([(0, 0), (0, 5)])
    view.clear_highlights()
    view.show_completion_message()
    view.show_error_message("Test error")
    view.clear_message()
    view.attach_event_listeners(lambda r, c: None)
    view.mark_solver_filled_cells([(1, 1)])
    
    print("✓ GameView non-browser context test passed")


if __name__ == "__main__":
    test_game_view_initialization()
    test_game_view_custom_container()
    test_game_view_methods_exist()
    test_game_view_non_browser_context()
    print("\n✅ All GameView tests passed!")
