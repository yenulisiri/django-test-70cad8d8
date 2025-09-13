from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculator_add(self):
        calculator = Calculator()
        result = calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)

    def test_calculator_subtract(self):
        calculator = Calculator()
        result = calculator.subtract(5.0, 3.0)
        self.assertEqual(result, 2.0)

    def test_calculator_multiply(self):
        calculator = Calculator()
        result = calculator.multiply(5.0, 3.0)
        self.assertEqual(result, 15.0)

    def test_calculator_divide(self):
        calculator = Calculator()
        result = calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)

    def test_calculator_divide_by_zero(self):
        calculator = Calculator()
        with self.assertRaises(ValueError) as context:
            calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_calculator_get_result(self):
        calculator = Calculator()
        self.assertEqual(calculator.get_result(), 0.0)

    def test_calculator_clear(self):
        calculator = Calculator()
        calculator.result = 10.0
        calculator.clear()
        self.assertEqual(calculator.result, 0.0)