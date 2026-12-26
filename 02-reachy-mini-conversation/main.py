class ReachySim:
    def __init__(self,personality="friendly"):
        self.personality=personality;self.muted=False;self.connected=False;self.head={"pitch":0,"yaw":0};self.transcript=[]
    def connect(self): self.connected=True; self.head["pitch"]=15; return "connected"
    def toggle_mute(self): self.muted=not self.muted; return self.muted
    def reply(self,text):
        if not self.connected: return "[not connected]"
        if self.muted: return "[muted]"
        self.transcript.append(("user",text))
        low=text.lower()
        ans="你好，我是 Reachy Mini 模擬版。" if ("你好" in text or "hello" in low) else f"[{self.personality}] 我聽到了：{text}"
        self.head["yaw"]=10 if "左" in text else -10 if "右" in text else 0
        self.transcript.append(("reachy",ans)); return ans
if __name__=="__main__":
    r=ReachySim(); print(r.connect()); print(r.reply("你好")); print(r.reply("看左邊"),r.head)
