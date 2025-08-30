# sase_project/src/language/parser.py

# --------------------------------------------------------------------------
#                           SASL PARSER
# --------------------------------------------------------------------------

def parse_sasl_command(command_string: str) -> dict:
    """
    @brief Parses a SASL command string into a structured dictionary.
    
    This function breaks down a command like "CREATE AMPLIFIER opamp_1 WITH GAIN 2.5"
    into its constituent parts for the compiler to use.
    
    @param command_string The SASL command to be parsed.
    @return A dictionary containing the parsed command.
    """
    parts = command_string.split()
    parsed_command = {
        "action": parts[0].upper(),
        "object_type": parts[1].upper(),
        "object_name": parts[2],
        "parameters": {}
    }
    
    # Look for the "WITH" keyword to parse parameters
    if "WITH" in parts:
        with_index = parts.index("WITH")
        for i in range(with_index + 1, len(parts), 2):
            param_key = parts[i].lower()
            param_value = parts[i+1]
            
            # Convert numeric values from string to float
            try:
                parsed_command["parameters"][param_key] = float(param_value)
            except ValueError:
                parsed_command["parameters"][param_key] = param_value
                
    return parsed_command


if __name__ == "__main__":
    # Example of how to use the parser
    sasl_command = "CREATE AMPLIFIER opamp_1 WITH GAIN 2.5"
    parsed_result = parse_sasl_command(sasl_command)
    
    print("Original Command:", sasl_command)
    print("\nParsed Result:")
    print(parsed_result)