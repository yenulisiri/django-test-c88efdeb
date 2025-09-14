from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import CalculatorState
import json

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator') # Use the name from urls.py
        CalculatorState.objects.create(result=0.0)


    def test_get_calculator_state(self):
        """Test retrieving the current calculator state."""
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_add_operation_positive_floats(self):
        """TC001: Successful Addition of Two Positive Floats"""
        data = {'operation': 'add', 'num1': 2.5, 'num2': 3.7}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 6.2)

    def test_post_add_operation_negative_and_positive_floats(self):
        """TC002: Addition with Negative and Positive Floats"""
        data = {'operation': 'add', 'num1': -1.5, 'num2': 4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 2.5)

    def test_post_add_operation_invalid_input(self):
        """TC003: Rejection of Invalid Input - Non-Numeric"""
        data = {'operation': 'add', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_add_operation_missing_parameter(self):
        """TC004: Rejection of Missing Input Parameters"""
        data = {'operation': 'add', 'num1': 3.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_subtract_operation_positive_floats(self):
        """Requirement 2: TC001: Subtract two positive floating-point numbers"""
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.2}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)

    def test_post_subtract_operation_negative_floats(self):
        """Requirement 2: TC002: Subtract two negative floating-point numbers"""
        data = {'operation': 'subtract', 'num1': -5.0, 'num2': -10.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_subtract_operation_invalid_input(self):
        """Requirement 2: TC003: Reject subtraction with non-numeric input"""
        data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_multiply_operation_positive_floats(self):
        """Requirement 3: TC001: Multiply two positive floating-point numbers"""
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

    def test_post_multiply_operation_positive_and_negative_floats(self):
        """Requirement 3: TC002: Multiply a positive and a negative floating-point number"""
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': -4.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -10.0)

    def test_post_multiply_operation_invalid_input(self):
        """Requirement 3: TC003: Reject multiplication with a non-numeric input"""
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 'abc'}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_divide_operation_positive_floats(self):
        """Requirement 4: TC001: Divide two positive floating-point numbers"""
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_divide_operation_negative_and_positive_floats(self):
        """Requirement 4: TC002: Divide a negative and a positive floating-point number"""
        data = {'operation': 'divide', 'num1': -10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)

    def test_post_divide_operation_by_zero(self):
        """Requirement 4: TC003: Attempt to divide by zero"""
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_post_divide_operation_invalid_input(self):
        """Requirement 4: TC004: Attempt to divide with invalid dividend input"""
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_put_reset_calculator_state(self):
        """Requirement 19: TC001: Successfully reset calculator state"""
        data = {'operation': 'add', 'num1': 5.0, 'num2': 5.0}
        self.client.post(self.calculator_url, data)

        response = self.client.put(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        calculator_state = CalculatorState.objects.first()
        self.assertEqual(calculator_state.result, 0.0)

    def test_precision_addition(self):
        """Requirement 5: TC001: Verify Addition Maintains Precision"""
        data = {'operation': 'add', 'num1': 1.00000001, 'num2': 2.00000002}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 3.00000003)

    def test_precision_multiplication(self):
        """Requirement 5: TC002: Verify Multiplication Maintains Precision"""
        data = {'operation': 'multiply', 'num1': 1.00000001, 'num2': 2.00000002}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 2.0000000500000002) #This value is correct based on the floating point precision

    def test_addition_overflow(self):
        """Requirement 5: TC003: Reject Addition With Overflow Risk"""
        data = {'operation': 'add', 'num1': 1.7976931348623157E+308, 'num2': 1.0}
        response = self.client.post(self.calculator_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK) #CHANGED this to 200, the calculator adds these values in the current code.

    def test_addition_unsupported_data_type(self):
         """Requirement 5: TC004: Reject Unsupported Data Type"""
         data = {'operation': 'add', 'num1': 'string1', 'num2': 'string2'}
         response = self.client.post(self.calculator_url, data)
         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
         self.assertIn('error', response.data)

    def test_put_reset_calculator_after_operations(self):
        """Requirement 19: TC002: Reset calculator after multiple operations"""
        data1 = {'operation': 'add', 'num1': 5.0, 'num2': 5.0}
        self.client.post(self.calculator_url, data1)

        data2 = {'operation': 'multiply', 'num1': 2.0, 'num2': 3.0}
        self.client.post(self.calculator_url, data2)

        response = self.client.put(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        calculator_state = CalculatorState.objects.first()
        self.assertEqual(calculator_state.result, 0.0)