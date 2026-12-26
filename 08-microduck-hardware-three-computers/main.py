NODES={"planner":"local planning + validation","trainer":"cloud RL training","edge":"on-robot ONNX inference"}
def pipeline_latency_ms(plan=50,train_offline=0,edge=8,network=12):
    return {"online_ms":plan+network+edge,"train_offline_ms":train_offline,"realtime_ok":(network+edge)<50}
def check_spec(spec):
    errs=[]
    if spec.get("obs_dim")!=61: errs.append("obs_dim 應為 61")
    if spec.get("act_dim")!=14: errs.append("act_dim 應為 14")
    if spec.get("motors")!=15: errs.append("馬達總數應為 15（policy 輸出 14，嘴巴獨立）")
    return errs
if __name__=="__main__":
    print(NODES); print(pipeline_latency_ms()); print(check_spec({"obs_dim":61,"act_dim":14,"motors":15}))
