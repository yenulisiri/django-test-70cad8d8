from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculator
from .serializers import CalculatorSerializer

class CalculatorAPIView(APIView):
    def get(self, request):
        """Retrieve current calculator state."""
        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()
        serializer = CalculatorSerializer(calculator)
        return Response(serializer.data)

    def post(self, request):
        """Perform an operation."""
        calculator = Calculator.objects.first()
        if not calculator:
            calculator = Calculator.objects.create()

        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({"error": "Missing required fields."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format."}, status=status.HTTP_400_BAD_REQUEST)

        try:
            if operation == 'add':
                calculator.result = calculator.add(num1, num2)
            elif operation == 'subtract':
                calculator.result = calculator.subtract(num1, num2)
            elif operation == 'multiply':
                calculator.result = calculator.multiply(num1, num2)
            elif operation == 'divide':
                calculator.result = calculator.divide(num1, num2)
            else:
                return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

            calculator.save()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        """Clear the calculator."""
        calculator = Calculator.objects.first()
        if calculator:
            calculator.clear()
            calculator.save()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            calculator = Calculator.objects.create()
            serializer = CalculatorSerializer(calculator)
            return Response(serializer.data, status=status.HTTP_200_OK)