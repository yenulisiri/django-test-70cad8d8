from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculator_serializer_valid_data(self):
        calculator = Calculator.objects.create(result=10.5)
        serializer = CalculatorSerializer(calculator)
        self.assertEqual(serializer.data['result'], 10.5)

    def test_calculator_serializer_invalid_data(self):
        data = {'result': 'abc'}  # Invalid data type
        serializer = CalculatorSerializer(data=data)
        self.assertFalse(serializer.is_valid())