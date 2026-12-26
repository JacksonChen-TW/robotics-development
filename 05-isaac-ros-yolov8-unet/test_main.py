import unittest
from main import *
class T(unittest.TestCase):
 def test_vision(self):
  img=make_image(); self.assertEqual(detect(img)[0]["bbox"],[10,6,19,13]); self.assertEqual(sum(sum(r) for r in segment(img)),80)
if __name__=="__main__": unittest.main()
