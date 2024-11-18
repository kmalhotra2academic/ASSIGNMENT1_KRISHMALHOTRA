"""
Description: A class used to test the Mortgage class.
Author: {Student Name}
Date: {Date}
Usage: Use the tests encapsulated within this class to test the MortgagePayment class.
"""

from unittest import TestCase
from mortgage.mortgage import Mortgage
from mortgage.pixel_lookup import MortgageRate, PaymentFrequency

class MortgageTests(TestCase):
    """Test cases for the Mortgage class."""

    def test_invalid_loan_amount(self):
        with self.assertRaises(ValueError) as context:
            Mortgage(0, 'FIXED_5', 'MONTHLY', 15)
        self.assertEqual(str(context.exception), "Loan Amount must be positive.")

    def test_invalid_rate(self):
        with self.assertRaises(ValueError) as context:
            Mortgage(100000, 'INVALID_RATE', 'MONTHLY', 15)
        self.assertEqual(str(context.exception), "Rate provided is invalid.")

    def test_invalid_frequency(self):
        with self.assertRaises(ValueError) as context:
            Mortgage(100000, 'FIXED_5', 'INVALID_FREQ', 15)
        self.assertEqual(str(context.exception), "Frequency provided is invalid.")

    def test_invalid_amortization(self):
        with self.assertRaises(ValueError) as context:
            Mortgage(100000, 'FIXED_5', 'MONTHLY', 35)
        self.assertEqual(str(context.exception), "Amortization provided is invalid.")

    def test_valid_inputs(self):
        mortgage = Mortgage(100000, 'FIXED_5', 'MONTHLY', 20)
        self.assertTrue(mortgage)
