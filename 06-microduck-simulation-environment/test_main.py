import unittest
from main import *
class T(unittest.TestCase):
 def test_env(self):
  e=DuckEnv(0); self.assertEqual(e.step("sit")[0],(0,0)); self.assertEqual(run_parallel(4,5)["envs"],4)
if __name__=="__main__": unittest.main()
