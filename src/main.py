# sase_project/src/main.py

from sase_project.src.engine.simulator import run_simulation

# --------------------------------------------------------------------------
#                           MAIN ORCHESTRATOR
# --------------------------------------------------------------------------

if __name__ == "__main__":
    print("Welcome to the SASE Orchestrator.")
    print("Type a SASL command to begin, or 'exit' to quit.")
    
    # A simple command-line interface
    while True:
        command = input("SASL> ")
        if command.lower() == 'exit':
            print("Exiting SASE Orchestrator. Goodbye!")
            break
        
        try:
            run_simulation(command)
        except Exception as e:
            print(f"Error: Could not execute command. {e}")