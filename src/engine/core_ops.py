# sase_project/src/engine/core_ops.py

import numpy as np
from sase_project.src.models.tensor import SaseTensor
from sase_project.src.models.ssot import SSOTRegister

# --------------------------------------------------------------------------
#                       FUNDAMENTAL COMPOSITES (OPERATORS)
# --------------------------------------------------------------------------

def amplify(tensor: SaseTensor, layer: int, cell: int, gain: float) -> SaseTensor:
    """
    @brief Multiplies the value of a single cell by a given gain.
    
    @param tensor The input SASE tensor.
    @param layer The layer index (0-based).
    @param cell The cell index (0-based).
    @param gain The amplification factor.
    @return A new tensor with the amplified value.
    """
    result_tensor = SaseTensor()
    result_tensor.grid = tensor.grid.copy()
    result_tensor.set_cell(layer, cell, tensor.get_cell(layer, cell) * gain)
    return result_tensor

def invert(tensor: SaseTensor, layer: int, cell: int) -> SaseTensor:
    """
    @brief Inverts the value of a single cell.
    
    @param tensor The input SASE tensor.
    @param layer The layer index (0-based).
    @param cell The cell index (0-based).
    @return A new tensor with the inverted value.
    """
    result_tensor = SaseTensor()
    result_tensor.grid = tensor.grid.copy()
    result_tensor.set_cell(layer, cell, tensor.get_cell(layer, cell) * -1)
    return result_tensor

def sum_cells(tensor: SaseTensor, layer1: int, cell1: int, layer2: int, cell2: int, layer_out: int, cell_out: int) -> SaseTensor:
    """
    @brief Sums the values of two cells and stores the result in a third cell.
    
    @param tensor The input SASE tensor.
    @param layer1 The layer index of the first cell.
    @param cell1 The cell index of the first cell.
    @param layer2 The layer index of the second cell.
    @param cell2 The cell index of the second cell.
    @param layer_out The layer index for the output cell.
    @param cell_out The cell index for the output cell.
    @return A new tensor with the summed value.
    """
    result_tensor = SaseTensor()
    result_tensor.grid = tensor.grid.copy()
    sum_value = tensor.get_cell(layer1, cell1) + tensor.get_cell(layer2, cell2)
    result_tensor.set_cell(layer_out, cell_out, sum_value)
    return result_tensor


if __name__ == "__main__":
    # Example of how to use the core operators
    from sase_project.src.models.ssot import SSOTRegister
    
    tensor = SaseTensor()
    tensor.set_cell(0, 0, 10.0)
    tensor.set_cell(0, 1, 5.0)
    
    print("Original Tensor:")
    print(tensor)
    
    # Demonstrate amplify
    amplified = amplify(tensor, 0, 0, 2.5)
    print("\nTensor after amplification:")
    print(amplified)
    
    # Demonstrate sum_cells
    summed = sum_cells(tensor, 0, 0, 0, 1, 1, 0)
    print("\nTensor after summation:")
    print(summed)
    
    # Demonstrate invert
    inverted = invert(tensor, 0, 0)
    print("\nTensor after inversion:")
    print(inverted)