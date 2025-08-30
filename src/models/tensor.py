# sase_project/src/models/tensor.py

import numpy as np

# --------------------------------------------------------------------------
#                           SASE TENSOR DATA MODEL
# --------------------------------------------------------------------------

class SaseTensor:
    """
    @brief Represents the SASE computational grid.
    
    A 2-layer, 6-cell tensor that serves as the primary data structure for the engine.
    """
    def __init__(self, layers=2, cells_per_layer=6):
        """
        @brief Initializes the tensor.
        
        @param layers The number of layers in the tensor.
        @param cells_per_layer The number of cells in each layer.
        """
        # The core data structure is a NumPy array for efficient computation.
        self.grid = np.array([[0.0 for _ in range(cells_per_layer)] for _ in range(layers)])

    def get_cell(self, layer, cell):
        """
        @brief Returns the value of a specific cell.
        
        @param layer The layer index (0-based).
        @param cell The cell index (0-based).
        @return The value of the specified cell.
        """
        return self.grid[layer][cell]

    def set_cell(self, layer, cell, value):
        """
        @brief Sets the value of a specific cell.
        
        @param layer The layer index (0-based).
        @param cell The cell index (0-based).
        @param value The new value to set.
        """
        self.grid[layer][cell] = value

    def __repr__(self):
        """
        @brief Provides a string representation of the tensor.
        """
        return f"SaseTensor(grid=\n{self.grid})"


if __name__ == "__main__":
    # Example of how to use the SaseTensor class
    tensor = SaseTensor()
    print("Initial Tensor:")
    print(tensor)
    
    tensor.set_cell(0, 0, 10.0)
    print("\nTensor after setting cell (0, 0) to 10.0:")
    print(tensor)