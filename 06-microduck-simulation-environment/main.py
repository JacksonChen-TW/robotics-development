import random
class DuckEnv:
    def __init__(self,seed=0):
        self.rng=random.Random(seed); self.reset()
    def reset(self):
        self.x=self.y=0; self.steps=0; self.falls=0; return (self.x,self.y)
    def step(self,action):
        self.steps+=1
        dx,dy={"w":(0,1),"s":(0,-1),"a":(-1,0),"d":(1,0),"sit":(0,0)}.get(action,(0,0))
        self.x+=dx; self.y+=dy
        fell=self.rng.random()<0.05 and action!="sit"
        if fell: self.falls+=1; self.reset(); return (self.x,self.y),-1.0,True
        reward=1.0 if (self.x,self.y)==(3,3) else -0.01
        return (self.x,self.y),reward,(self.x,self.y)==(3,3)
def run_parallel(n=16,steps=20):
    envs=[DuckEnv(i) for i in range(n)]; total=0.0
    for _ in range(steps):
        for e in envs: total+=e.step("d" if e.x<3 else "w")[1]
    return {"envs":n,"total_reward":round(total,2),"falls":sum(e.falls for e in envs)}
if __name__=="__main__":
    print(run_parallel())
