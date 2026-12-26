import unittest
from main import *
class T(unittest.TestCase):
 def test_urdf(self):
  self.assertEqual(check_urdf(SAMPLE),[]); self.assertTrue(check_urdf('<robot><link name="a"/></robot>'))
if __name__=="__main__": unittest.main()
