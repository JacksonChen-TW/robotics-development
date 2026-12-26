import unittest,random
from main import *
class T(unittest.TestCase):
 def test_dims(self):
  p=Policy(); self.assertEqual(len(p.act([0]*61)),14); self.assertTrue(validate_deploy(p.spec()))
  with self.assertRaises(AssertionError): p.act([0]*60)
if __name__=="__main__": unittest.main()
