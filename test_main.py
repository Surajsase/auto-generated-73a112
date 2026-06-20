import unittest
from main import calculate_cube

class TestCubeCalculation(unittest.TestCase):
    """
    Test class for cube calculation function.
    """
    def test_cube_calculation(self):
        """
        Test the cube calculation function with different inputs.
        """
        self.assertEqual(calculate_cube(0), 0)
        self.assertEqual(calculate_cube(1), 1)
        self.assertEqual(calculate_cube(2), 8)
        self.assertEqual(calculate_cube(3), 27)
        self.assertEqual(calculate_cube(4), 64)
        self.assertEqual(calculate_cube(5), 125)

if __name__ == "__main__":
    unittest.main()