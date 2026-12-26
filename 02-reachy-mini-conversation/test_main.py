import unittest
from main import ReachySim
class T(unittest.TestCase):
 def test_chat_mute(self):
  r=ReachySim(); r.connect(); self.assertIn("Reachy",r.reply("你好")); r.toggle_mute(); self.assertEqual(r.reply("hi"),"[muted]")
if __name__=="__main__": unittest.main()
