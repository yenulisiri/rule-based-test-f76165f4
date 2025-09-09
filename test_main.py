import unittest
from unittest.mock import patch, MagicMock
from calculator import Calculator
from calculator_ui import CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_functionality(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_functionality(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_multiply_functionality(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_divide_functionality(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result(self):
        calculator = Calculator(10.0)
        self.assertEqual(calculator.getResult(), 10.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', return_value='6')
    @patch('builtins.print')
    def test_start_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Thank you for using Calculator!")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_start_clear(self, mock_print, mock_input):
        self.ui.calculator.add(5,5)
        self.ui.start()
        mock_print.assert_called_with("Calculator cleared!")

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_add(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any(" + " in call[0][0] for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_subtract(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any(" - " in call[0][0] for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_multiply(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any(" * " in call[0][0] for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['4', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_divide(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any(" / " in call[0][0] for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['4', '5', '0', '6'])
    @patch('builtins.print')
    def test_start_divide_by_zero(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Error: Cannot divide by zero" in call[0][0] for call in mock_print.call_args_list))

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Invalid choice! Please enter 1-6.")

    @patch('builtins.input', side_effect=['1', 'a', '5', '5', '6'])
    @patch('builtins.print')
    def test_start_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        self.assertTrue(any("Please enter a valid number!" in call[0][0] for call in mock_print.call_args_list))

    @patch('builtins.input', return_value='123')
    def test_get_number_input_valid(self, mock_input):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 123.0)

    @patch('builtins.input', side_effect=['abc', '123'])
    @patch('builtins.print')
    def test_get_number_input_invalid_then_valid(self, mock_print, mock_input):
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 123.0)
        self.assertTrue(any("Please enter a valid number!" in call[0][0] for call in mock_print.call_args_list))

if __name__ == '__main__':
    unittest.main()