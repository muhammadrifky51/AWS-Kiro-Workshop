"""Game view for Sudoku application - handles DOM manipulation and rendering"""

try:
    from browser import document, html
    BROWSER_CONTEXT = True
except ImportError:
    BROWSER_CONTEXT = False


class GameView:
    """Manages DOM manipulation and visual presentation of the Sudoku grid"""
    
    def __init__(self, grid_container_id='grid'):
        """
        Initialize the GameView
        
        Args:
            grid_container_id: ID of the DOM element to render the grid into
        """
        self.grid_container_id = grid_container_id
        self.cell_elements = {}  # Maps (row, col) to DOM element
        self.message_element_id = 'message'
    
    def render_grid(self, grid):
        """
        Renders the complete 9x9 grid to DOM
        
        Args:
            grid: Grid object to render
        """
        if not BROWSER_CONTEXT:
            return
        
        # Get the grid container
        grid_container = document[self.grid_container_id]
        
        # Clear existing content
        grid_container.clear()
        self.cell_elements = {}
        
        # Create 81 cells (9x9 grid)
        for row in range(9):
            for col in range(9):
                cell = grid.get_cell(row, col)
                
                # Create cell div
                cell_div = html.DIV(Class='cell')
                cell_div.attrs['data-row'] = str(row)
                cell_div.attrs['data-col'] = str(col)
                
                # Set cell content and styling based on state
                self._update_cell_element(cell_div, cell)
                
                # Store reference to cell element
                self.cell_elements[(row, col)] = cell_div
                
                # Add to grid
                grid_container <= cell_div
    
    def update_cell(self, row, col, cell):
        """
        Updates a single cell in the DOM
        
        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            cell: Cell object with current state
        """
        if not BROWSER_CONTEXT:
            return
        
        if (row, col) in self.cell_elements:
            cell_element = self.cell_elements[(row, col)]
            self._update_cell_element(cell_element, cell)
    
    def _update_cell_element(self, cell_element, cell):
        """
        Updates a cell DOM element based on cell state
        
        Args:
            cell_element: DOM element to update
            cell: Cell object with current state
        """
        if not BROWSER_CONTEXT:
            return
        
        # Clear existing classes
        cell_element.classList.remove('given', 'user-input', 'solver-filled', 'conflict', 'empty')
        
        # Set cell value
        if cell.value is not None:
            cell_element.text = str(cell.value)
        else:
            cell_element.text = ''
        
        # Apply appropriate styling classes
        if cell.is_conflict:
            cell_element.classList.add('conflict')
        
        if cell.is_given:
            cell_element.classList.add('given')
        elif cell.value is not None:
            # Check if this is a solver-filled cell or user input
            # For now, we'll treat all non-given filled cells as user input
            # The controller will need to track solver-filled cells separately
            cell_element.classList.add('user-input')
        else:
            cell_element.classList.add('empty')
    
    def highlight_conflicts(self, conflicts):
        """
        Highlights cells with conflicts
        
        Args:
            conflicts: List of (row, col) tuples for conflicting cells
        """
        if not BROWSER_CONTEXT:
            return
        
        # First clear all existing conflict highlights
        self.clear_highlights()
        
        # Add conflict class to specified cells
        for row, col in conflicts:
            if (row, col) in self.cell_elements:
                cell_element = self.cell_elements[(row, col)]
                cell_element.classList.add('conflict')
    
    def clear_highlights(self):
        """Removes all conflict highlights"""
        if not BROWSER_CONTEXT:
            return
        
        # Remove conflict class from all cells
        for cell_element in self.cell_elements.values():
            cell_element.classList.remove('conflict')
    
    def show_completion_message(self):
        """Displays success message when puzzle is completed"""
        if not BROWSER_CONTEXT:
            return
        
        message_element = document[self.message_element_id]
        message_element.text = '🎉 Congratulations! Puzzle completed!'
        message_element.classList.remove('error')
        message_element.classList.add('success')
    
    def show_error_message(self, message):
        """
        Displays error message
        
        Args:
            message: Error message to display
        """
        if not BROWSER_CONTEXT:
            return
        
        message_element = document[self.message_element_id]
        message_element.text = message
        message_element.classList.remove('success')
        message_element.classList.add('error')
    
    def clear_message(self):
        """Clears any displayed message"""
        if not BROWSER_CONTEXT:
            return
        
        message_element = document[self.message_element_id]
        message_element.text = ''
        message_element.classList.remove('success', 'error')
    
    def attach_event_listeners(self, on_cell_click):
        """
        Attaches click and input handlers to grid cells
        
        Args:
            on_cell_click: Callback function for cell click events
                          Should accept (row, col) as arguments
        """
        if not BROWSER_CONTEXT:
            return
        
        # Attach click handlers to all cells
        for (row, col), cell_element in self.cell_elements.items():
            # Create a closure to capture row and col
            def make_handler(r, c):
                def handler(event):
                    on_cell_click(r, c)
                return handler
            
            cell_element.bind('click', make_handler(row, col))
    
    def mark_solver_filled_cells(self, solver_filled_positions):
        """
        Marks specific cells as solver-filled (distinct from user input)
        
        Args:
            solver_filled_positions: List of (row, col) tuples for solver-filled cells
        """
        if not BROWSER_CONTEXT:
            return
        
        for row, col in solver_filled_positions:
            if (row, col) in self.cell_elements:
                cell_element = self.cell_elements[(row, col)]
                cell_element.classList.remove('user-input')
                cell_element.classList.add('solver-filled')
