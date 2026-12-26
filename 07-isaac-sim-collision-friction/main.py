import math
def stopping_distance(v,mu,g=9.81):
    if mu<=0: return math.inf
    return v*v/(2*mu*g)
def slide(v,mu,dt=0.01):
    x=0.0
    while v>0:
        x+=v*dt; v=max(0.0,v-mu*9.81*dt)
    return x
def check_part(part):
    errs=[]
    if not part.get("collider"): errs.append("缺 collider")
    if part.get("dynamic") and part.get("mass",0)<=0: errs.append("dynamic 需要正質量")
    if part.get("friction") is None: errs.append("缺 physics material friction")
    return errs
if __name__=="__main__":
    for mu in [0.1,0.5,1.0]: print(mu,round(stopping_distance(2,mu),3),round(slide(2,mu),3))
    print(check_part({"collider":"convex","dynamic":True,"mass":1.0,"friction":0.5}))
