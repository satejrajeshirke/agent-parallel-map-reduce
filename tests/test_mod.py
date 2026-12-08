import unittest
from map_red.mod import map_reduce
class T(unittest.TestCase):
    def test_mr(self): self.assertEqual(map_reduce([1,2,3], lambda x: x*2, sum), 12)
