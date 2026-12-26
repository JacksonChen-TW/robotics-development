import json,math,random
OBS_DIM=61; ACT_DIM=14
class Policy:
    def __init__(self,seed=0):
        rng=random.Random(seed)
        self.w=[[rng.uniform(-0.08,0.08) for _ in range(OBS_DIM)] for _ in range(ACT_DIM)]
        self.b=[0.0]*ACT_DIM
    def act(self,obs):
        assert len(obs)==OBS_DIM, f"obs 必須 {OBS_DIM} 維"
        return [math.tanh(sum(w*x for w,x in zip(row,obs))+b) for row,b in zip(self.w,self.b)]
    def spec(self): return {"obs_dim":OBS_DIM,"act_dim":ACT_DIM,"format":"policy-spec-json (模擬版，非 ONNX binary)"}
def domain_randomize(base,rng):
    return {k:v*rng.uniform(0.85,1.15) for k,v in base.items()}
def validate_deploy(spec):
    return spec["obs_dim"]==61 and spec["act_dim"]==14
if __name__=="__main__":
    p=Policy(); obs=[0.01*i for i in range(61)]
    print("action:",[round(x,3) for x in p.act(obs)])
    print(json.dumps(p.spec(),ensure_ascii=False)); print("deploy ok:",validate_deploy(p.spec()))
    print("DR:",domain_randomize({"mass":0.825,"friction":0.8},random.Random(1)))
