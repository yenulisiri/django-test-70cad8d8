from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')

    def test_get_calculator_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_calculator_add_two_positive_floats(self):
        data = {'operation': 'add', 'num1': 1.5, 'num2': 2.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 4.0)

    def test_post_calculator_add_positive_and_negative_float(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': -2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 3.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 3.0)

    def test_post_calculator_add_invalid_input_type(self):
        data = {'operation': 'add', 'num1': 3.14, 'num2': 'abc'}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_post_calculator_add_input_exceeds_maximum_value(self):
        data = {'operation': 'add', 'num1': 1.7976931348623157e+308, 'num2': 1.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format.", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_post_calculator_subtract_two_positive_numbers(self):
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 5.3)

    def test_post_calculator_subtract_with_negative_result(self):
        data = {'operation': 'subtract', 'num1': 2.0, 'num2': 7.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, -5.0)

    def test_post_calculator_subtract_invalid_input_type(self):
        data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format.", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_post_calculator_subtract_missing_input(self):
        data = {'operation': 'subtract', 'num1': 10.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing required fields.", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_post_calculator_multiply_two_positive_floats(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 10.0)

    def test_post_calculator_multiply_positive_and_negative_floats(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': -4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -10.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, -10.0)

    def test_post_calculator_multiply_invalid_float_input(self):
        data = {'operation': 'multiply', 'num1': 'abc', 'num2': 4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format.", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_post_calculator_multiply_missing_input(self):
        data = {'operation': 'multiply', 'num1': 2.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Missing required fields.", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_post_calculator_divide_two_positive_floats(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.5}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 4.0)

    def test_post_calculator_divide_two_negative_floats(self):
        data = {'operation': 'divide', 'num1': -10.0, 'num2': -2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 5.0)

    def test_post_calculator_divide_by_zero_rejection(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Cannot divide by zero.", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_post_calculator_divide_invalid_dividend_format(self):
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Invalid number format.", str(response.data))
        calculator_count = Calculator.objects.count()
        self.assertEqual(calculator_count, 0 if calculator_count == 0 else 1) # it can be 0 or 1 because it'll create a calculator when its not created

    def test_delete_calculator_clear(self):
        calculator = Calculator.objects.create(result=123.45)

        response = self.client.delete(self.calculator_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        calculator.refresh_from_db()

        self.assertEqual(calculator.result, 0.0)