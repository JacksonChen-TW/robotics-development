import unittest
from main import *
class T(unittest.TestCase):
 def test_patch(self):
  c=check_patched(patch_dockerfile("torchcodec numpy==1.26.0")); self.assertTrue(all(c.values()))
  self.assertEqual(assign_devices(["/dev/ttyACM0","/dev/ttyACM1"])["ROBOT_PORT"],"/dev/ttyACM1")
if __name__=="__main__": unittest.main()
