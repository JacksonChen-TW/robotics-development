JOINTS=["shoulder_pan","shoulder_lift","elbow_flex","wrist_flex","wrist_roll","gripper"]
class Arm:
    def __init__(self,name,port):
        self.name=name;self.port=port;self.pos={j:0.0 for j in JOINTS};self.limits={}
    def calibrate(self,ranges):
        for j,(lo,hi) in ranges.items():
            assert lo<hi; self.limits[j]=(lo,hi); self.pos[j]=(lo+hi)/2
        return dict(self.pos)
    def move(self,target):
        for j,v in target.items():
            lo,hi=self.limits.get(j,(-180,180)); self.pos[j]=max(lo,min(hi,v))
        return dict(self.pos)
def check_config(cfg):
    errs=[]
    if cfg.get("TELEOP_PORT")==cfg.get("ROBOT_PORT"): errs.append("leader/follower port 不可相同")
    if cfg.get("CAMERA_GRIPPER")==cfg.get("CAMERA_EXTERNAL"): errs.append("相機 index 不可相同")
    if cfg.get("numpy")!="2.0.0": errs.append("numpy 預期 2.0.0")
    if cfg.get("attention")!="sdpa": errs.append("Thor 版 attention 應為 sdpa")
    return errs
def teleop_step(leader,follower,delta):
    target={j:leader.pos[j]+delta.get(j,0) for j in JOINTS}; leader.move(target); return follower.move(target)
if __name__=="__main__":
    ranges={j:(-90,90) for j in JOINTS}; ranges["gripper"]=(0,100)
    leader=Arm("leader","/dev/ttyACM0"); follower=Arm("follower","/dev/ttyACM1")
    leader.calibrate(ranges); follower.calibrate(ranges)
    print("follower:",teleop_step(leader,follower,{"shoulder_pan":20,"gripper":30}))
    print("config errors:",check_config({"TELEOP_PORT":"/dev/ttyACM0","ROBOT_PORT":"/dev/ttyACM1","CAMERA_GRIPPER":0,"CAMERA_EXTERNAL":2,"numpy":"2.0.0","attention":"sdpa"}))
