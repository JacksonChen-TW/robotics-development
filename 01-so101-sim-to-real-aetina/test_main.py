import unittest
from main import *
class T(unittest.TestCase):
 def test_teleop_and_config(self):
  r={j:(-90,90) for j in JOINTS}; a=Arm("l","/dev/ttyACM0"); b=Arm("f","/dev/ttyACM1"); a.calibrate(r); b.calibrate(r)
  self.assertEqual(teleop_step(a,b,{"elbow_flex":10})["elbow_flex"],10)
  self.assertTrue(check_config({"TELEOP_PORT":"x","ROBOT_PORT":"x"}))
if __name__=="__main__": unittest.main()
