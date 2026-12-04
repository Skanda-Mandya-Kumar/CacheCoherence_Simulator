import unittest
from model import *

class ModelTest(unittest.TestCase):
    def test_reference(self):
        m=MESI(2); self.assertEqual(m.access(0),("E","I")); self.assertEqual(m.access(1),("S","S")); self.assertEqual(m.access(1,True),("I","M"))

if __name__ == "__main__": unittest.main()
