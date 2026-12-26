import unittest
from main import *
class T(unittest.TestCase):
 def test_arch(self):
  self.assertTrue(pipeline_latency_ms()["realtime_ok"]); self.assertEqual(check_spec({"obs_dim":61,"act_dim":14,"motors":15}),[])
if __name__=="__main__": unittest.main()
