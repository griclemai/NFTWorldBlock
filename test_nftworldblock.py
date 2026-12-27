# test_nftworldblock.py
"""
Tests for NFTWorldBlock module.
"""

import unittest
from nftworldblock import NFTWorldBlock

class TestNFTWorldBlock(unittest.TestCase):
    """Test cases for NFTWorldBlock class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTWorldBlock()
        self.assertIsInstance(instance, NFTWorldBlock)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTWorldBlock()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
