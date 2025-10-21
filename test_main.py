import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI  # Import actual classes from main.py

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(10.5, 5.2)
        self.assertEqual(result, 15.7)
        self.assertEqual(self.calculator.getResult(), 15.7)

    def test_add_negative_floats(self):
        result = self.calculator.add(-10.5, -5.2)
        self.assertEqual(result, -15.7)
        self.assertEqual(self.calculator.getResult(), -15.7)

    def test_subtract_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_floats(self):
        result = self.calculator.subtract(-5.0, 2.5)
        self.assertEqual(result, -7.5)
        self.assertEqual(self.calculator.getResult(), -7.5)

    def test_multiply_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_negative_float(self):
        result = self.calculator.multiply(3.0, -2.0)
        self.assertEqual(result, -6.0)
        self.assertEqual(self.calculator.getResult(), -6.0)

    def test_divide_positive_floats(self):
        result = self.calculator.divide(10.0, 2.5)
        self.assertEqual(result, 4.0)
        self.assertEqual(self.calculator.getResult(), 4.0)

    def test_divide_negative_dividend(self):
        result = self.calculator.divide(-15.0, 3.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero(self):
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            result = self.calculator.divide(5.0, 0.0)
            self.assertIsNone(result)
            self.assertEqual(self.calculator.getResult(), 0.0)
            self.assertIn("Error: Division by zero is not allowed.", mock_stdout.getvalue())

    def test_get_result(self):
        self.calculator.result = 42.0
        self.assertEqual(self.calculator.getResult(), 42.0)

    def test_clear(self):
        self.calculator.result = 10.0
        with patch('sys.stdout', new_callable=StringIO) as mock_stdout:
            self.calculator.clear()
            self.assertEqual(self.calculator.getResult(), 0.0)
            self.assertIn("Clearing calculator. Previous result was 10.0.", mock_stdout.getvalue())
            self.assertIn("Calculator cleared. Result is now 0.0.", mock_stdout.getvalue())

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
    
    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_add(self, mock_stdout, mock_input):
        mock_input.side_effect = ['1', '10.5', '5.2', '6']
        with self.assertRaises(SystemExit) as cm:
            self.ui.start()
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("10.5 + 5.2 = 15.7", mock_stdout.getvalue())
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 15.7)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtract(self, mock_stdout, mock_input):
        mock_input.side_effect = ['2', '10.5', '5.2', '6']
        with self.assertRaises(SystemExit) as cm:
            self.ui.start()
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("10.5 - 5.2 = 5.3", mock_stdout.getvalue())
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.3)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiply(self, mock_stdout, mock_input):
        mock_input.side_effect = ['3', '2.5', '4.0', '6']
        with self.assertRaises(SystemExit) as cm:
            self.ui.start()
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("2.5 * 4.0 = 10.0", mock_stdout.getvalue())
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 10.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide(self, mock_stdout, mock_input):
        mock_input.side_effect = ['4', '10.0', '2.0', '6']
        with self.assertRaises(SystemExit) as cm:
            self.ui.start()
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("10.0 / 2.0 = 5.0", mock_stdout.getvalue())
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_divide_by_zero(self, mock_stdout, mock_input):
        mock_input.side_effect = ['4', '10.0', '0.0', '6']
        with self.assertRaises(SystemExit) as cm:
            self.ui.start()
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("Error: Division by zero is not allowed.", mock_stdout.getvalue())
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear(self, mock_stdout, mock_input):
        self.calculator.add(5, 5)
        mock_input.side_effect = ['5', '6']
        with self.assertRaises(SystemExit) as cm:
            self.ui.start()
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("Clearing calculator. Previous result was 10.0.", mock_stdout.getvalue())
        self.assertIn("Calculator cleared. Result is now 0.0.", mock_stdout.getvalue())
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, mock_stdout, mock_input):
        mock_input.side_effect = ['7', '6']
        with self.assertRaises(SystemExit) as cm:
            self.ui.start()
        self.assertEqual(cm.exception.code, 0)
        self.assertIn("Invalid choice. Please select an option from 1 to 6.", mock_stdout.getvalue())
        self.assertIn("Exiting Calculator. Goodbye!", mock_stdout.getvalue())

    @patch('builtins.input', side_effect=['invalid', '10.0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_getNumberInput_invalid_then_valid(self, mock_stdout, mock_input):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 10.0)
        self.assertIn("Invalid input. Please enter a valid floating-point number.", mock_stdout.getvalue())

    @patch('builtins.input', return_value='10.0')
    def test_getNumberInput_valid(self, mock_input):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 10.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_add(self, mock_stdout, mock_input):
        mock_input.side_effect = ['5.0', '3.0']
        self.ui.performCalculation("add")
        self.assertIn("5.0 + 3.0 = 8.00", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 8.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_subtract(self, mock_stdout, mock_input):
        mock_input.side_effect = ['5.0', '3.0']
        self.ui.performCalculation("subtract")
        self.assertIn("5.0 - 3.0 = 2.00", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 2.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_multiply(self, mock_stdout, mock_input):
        mock_input.side_effect = ['5.0', '3.0']
        self.ui.performCalculation("multiply")
        self.assertIn("5.0 * 3.0 = 15.00", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 15.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_divide(self, mock_stdout, mock_input):
        mock_input.side_effect = ['6.0', '3.0']
        self.ui.performCalculation("divide")
        self.assertIn("6.0 / 3.0 = 2.00", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 2.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_divide_by_zero(self, mock_stdout, mock_input):
        mock_input.side_effect = ['6.0', '0.0']
        self.ui.performCalculation("divide")
        self.assertIn("Error: Division by zero is not allowed.", mock_stdout.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input')
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_invalid_operation(self, mock_stdout, mock_input):
        self.ui.performCalculation("invalid")
        self.assertIn("Application Error: Unknown operation 'invalid' requested.", mock_stdout.getvalue())
        
    @patch('builtins.input', side_effect=['abc', '10.0', '5.0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_invalid_input_first_number(self, mock_stdout, mock_input):
        self.ui.performCalculation("add")
        self.assertIn("Invalid input. Please enter a valid floating-point number.", mock_stdout.getvalue())
        self.assertIn("Calculation Result: 10.0 + 5.0 = 15.00", mock_stdout.getvalue())
        
    @patch('builtins.input', side_effect=['10.0', 'abc', '5.0'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_performCalculation_invalid_input_second_number(self, mock_stdout, mock_input):
        self.ui.performCalculation("add")
        self.assertIn("Invalid input. Please enter a valid floating-point number.", mock_stdout.getvalue())
        self.assertIn("Calculation Result: 10.0 + 5.0 = 15.00", mock_stdout.getvalue())

if __name__ == '__main__':
    unittest.main()