import unittest
from main import *
class T(unittest.TestCase):
 def test_friction(self):
  self.assertGreater(stopping_distance(2,0.1),stopping_distance(2,1.0))
  self.assertAlmostEqual(slide(2,0.5),stopping_distance(2,0.5),delta=0.05)
  self.assertTrue(check_part({}))
if __name__=="__main__": unittest.main()
