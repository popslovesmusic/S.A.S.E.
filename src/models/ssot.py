# sase_project/src/models/ssot.py

# --------------------------------------------------------------------------
#                           SASE SSOT DATA MODEL
# --------------------------------------------------------------------------

class SSOTRegister:
    """
    @brief Represents the Single Source of Truth for a SASE cell.
    
    This register holds the rules, history, and weights that define a tensor's behavior.
    """
    def __init__(self):
        """
        @brief Initializes the SSOT register with empty dictionaries and lists.
        """
        self.rules = {}      # Stores the operational rules (e.g., gain, cutoff_frequency)
        self.history = []    # Stores historical data for reinforcement learning
        self.weights = {}    # Stores the tensor's "behavioral biases"

    def program(self, key, value):
        """
        @brief Programs a rule or parameter into the SSOT register.
        
        @param key The key for the rule (e.g., 'gain', 'cutoff_frequency').
        @param value The value of the rule.
        """
        self.rules[key] = value
        
    def __repr__(self):
        """
        @brief Provides a string representation of the SSOT register.
        """
        return f"SSOTRegister(rules={self.rules}, history={self.history}, weights={self.weights})"


if __name__ == "__main__":
    # Example of how to use the SSOTRegister class
    ssot = SSOTRegister()
    print("Initial SSOT Register:")
    print(ssot)
    
    ssot.program('function_type', 'amplifier')
    ssot.program('gain', 2.5)
    print("\nSSOT Register after programming:")
    print(ssot)