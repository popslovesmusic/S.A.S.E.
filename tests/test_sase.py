# sase_project/tests/test_sase.py

import unittest
import numpy as np
from sase_project.src.language.parser import parse_sasl_command
from sase_project.src.language.compiler import sase_compiler
from sase_project.src.engine.core_ops import amplify, sum_cells
from sase_project.src.models.tensor import SaseTensor

class TestSASE(unittest.TestCase):
    
    def setUp(self):
        """Setup a fresh tensor for each test."""
        self.tensor = SaseTensor()
        self.tensor.set_cell(0, 0, 10.0)
        self.tensor.set_cell(0, 1, 5.0)

    def test_amplify_operator(self):
        """Test the core amplify operator."""
        amplified = amplify(self.tensor, 0, 0, 2.0)
        self.assertEqual(amplified.get_cell(0, 0), 20.0)

    def test_sum_operator(self):
        """Test the core sum operator."""
        summed = sum_cells(self.tensor, 0, 0, 0, 1, 1, 0)
        self.assertEqual(summed.get_cell(1, 0), 15.0)

    def test_parser_and_compiler_integration(self):
        """Test the full flow from a SASL command to an executed action."""
        command = "CREATE AMPLIFIER test_amp WITH GAIN 3.0"
        parsed = parse_sasl_command(command)
        
        # The compiler in our prototype amplifies cell (0, 0)
        new_tensor = sase_compiler(parsed, self.tensor)
        self.assertEqual(new_tensor.get_cell(0, 0), 30.0)

if __name__ == '__main__':
    unittest.main()