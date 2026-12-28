# test_mlcoderbootcamp.py
"""
Tests for MLCoderBootcamp module.
"""

import unittest
from mlcoderbootcamp import MLCoderBootcamp

class TestMLCoderBootcamp(unittest.TestCase):
    """Test cases for MLCoderBootcamp class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MLCoderBootcamp()
        self.assertIsInstance(instance, MLCoderBootcamp)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MLCoderBootcamp()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
