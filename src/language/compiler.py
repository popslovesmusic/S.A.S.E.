# sase_project/src/language/compiler.py

import numpy as np
from sase_project.src.models.tensor import SaseTensor
from sase_project.src.models.ssot import SSOTRegister
from sase_project.src.engine.core_ops import amplify, invert, sum_cells

# --------------------------------------------------------------------------
#                           SASL COMPILER
# --------------------------------------------------------------------------

def sase_compiler(parsed_command: dict, tensor: SaseTensor) -> SaseTensor:
    """
    @brief Translates a parsed SASL command into an executable action.
    
    This function acts as the "brain" of the engine, interpreting commands
    and executing the corresponding operators on the tensor.
    
    @param parsed_command The dictionary containing the parsed command.
    @param tensor The current state of the SASE tensor.
    @return The modified tensor after the action is executed.
    """
    action = parsed_command.get("action")
    object_type = parsed_command.get("object_type")
    parameters = parsed_command.get("parameters", {})
    
    if action == "CREATE" and object_type == "AMPLIFIER":
        print(f"Compiled: Creating an Amplifier...")
        gain = parameters.get("gain", 1.0)
        # For demonstration, we apply the action to a fixed cell (0, 0)
        output_tensor = amplify(tensor, 0, 0, gain)
        print(f"Action: Amplified cell (0, 0) by {gain}")
        return output_tensor
    
    # In a full implementation, this would handle all other commands.
    
    return tensor


if __name__ == "__main__":
    # This is a demonstration of how the compiler works.
    # It requires a functional parser and core operators.
    from sase_project.src.language.parser import parse_sasl_command
    
    # Create an initial tensor
    tensor_state = SaseTensor()
    tensor_state.set_cell(0, 0, 10.0)
    
    # The SASL command we want to compile
    sasl_command = "CREATE AMPLIFIER amp_A WITH GAIN 2.5"
    
    print("Initial Tensor State:")
    print(tensor_state)
    
    # 1. Parse the command
    parsed_result = parse_sasl_command(sasl_command)
    print("\nParsed Command:")
    print(parsed_result)
    
    # 2. Compile and execute the action
    new_tensor_state = sase_compiler(parsed_result, tensor_state)
    
    print("\nFinal Tensor State After Compilation:")
    print(new_tensor_state)