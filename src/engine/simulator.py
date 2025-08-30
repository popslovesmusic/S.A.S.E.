# sase_project/src/engine/simulator.py

import numpy as np
import matplotlib.pyplot as plt
from sase_project.src.models.tensor import SaseTensor
from sase_project.src.models.ssot import SSOTRegister
from sase_project.src.engine.core_ops import amplify, invert, sum_cells
from sase_project.src.language.parser import parse_sasl_command
from sase_project.src.language.compiler import sase_compiler

# --------------------------------------------------------------------------
#                           SASE SIMULATOR
# --------------------------------------------------------------------------

def run_simulation(command: str):
    """
    @brief Runs a complete simulation from a SASL command to a final result.
    
    This function acts as the main execution loop for the SASE prototype.
    
    @param command The SASL command to be executed.
    """
    print(f"--- Running Simulation for command: '{command}' ---")
    
    # 1. Initialize the tensor
    tensor = SaseTensor()
    print("Initial Tensor:")
    print(tensor)
    
    # 2. Parse the command
    parsed_command = parse_sasl_command(command)
    print("\nParsed Command:")
    print(parsed_command)
    
    # 3. Compile and execute the command
    modified_tensor = sase_compiler(parsed_command, tensor)
    print("\nFinal Tensor:")
    print(modified_tensor)


def simulate_low_pass_filter(input_signal, R, C):
    """
    @brief Simulates a low-pass filter using the principles of an op-amp circuit.
    
    @param input_signal A NumPy array representing the signal.
    @param R The resistance value in Ohms.
    @param C The capacitance value in Farads.
    @return The filtered signal as a NumPy array.
    """
    # Time step (dt) is the inverse of the sampling rate
    dt = 1.0 / 44100.0
    
    output_signal = np.zeros_like(input_signal)
    tau = R * C
    
    # The filter equation is applied to each sample of the signal
    for i in range(1, len(input_signal)):
        output_signal[i] = output_signal[i-1] + (dt / tau) * (input_signal[i-1] - output_signal[i-1])
        
    return output_signal


if __name__ == "__main__":
    # --- Demonstration of the full simulation flow ---
    
    # Example 1: Basic amplifier command
    sasl_command = "CREATE AMPLIFIER amp_A WITH GAIN 2.5"
    run_simulation(sasl_command)
    
    # Example 2: Low-pass filter simulation
    print("\n--- Low-Pass Filter Demonstration ---")
    
    duration = 1.0
    sampling_rate = 44100
    num_samples = int(duration * sampling_rate)
    time_array = np.linspace(0, duration, num_samples, endpoint=False)
    
    low_frequency_signal = np.sin(2 * np.pi * 100 * time_array)
    high_frequency_signal = 0.5 * np.sin(2 * np.pi * 2000 * time_array)
    input_signal = low_frequency_signal + high_frequency_signal

    R1 = 1000.0
    C1 = 0.1e-6
    
    filtered_signal = simulate_low_pass_filter(input_signal, R1, C1)
    
    plt.figure(figsize=(12, 6))
    plt.plot(time_array, input_signal, label='Original Signal', color='gray')
    plt.plot(time_array, filtered_signal, label='Filtered Signal', color='red')
    plt.title('Low-Pass Filter Simulation')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid(True)
    plt.show()