from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import CalculatorState
from testapp.serializers import CalculatorStateSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_state = CalculatorState.objects.create(result=5.0)

    def test_calculator_state_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {'result': 10.0}
        serializer = CalculatorStateSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.assertEqual(CalculatorState.objects.count(), 2) #One created during setup, one from here

    def test_calculator_state_serializer_invalid_data(self):
        """Test serializer with invalid data (e.g., non-numeric result)."""
        data = {'result': 'abc'}
        serializer = CalculatorStateSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('result', serializer.errors)