def patch_dockerfile(text):
    out=[]
    for line in text.splitlines():
        line=line.replace("torchcodec ","").replace("torchcodec","")
        line=line.replace("numpy==1.26.0","numpy==2.0.0").replace("triton==3.3.1","triton==3.8.0")
        out.append(line)
    out.append("# attention: sdpa (FlashAttention omitted for Thor sim check)")
    return "\n".join(out)
def check_patched(text):
    return {"no_torchcodec":"torchcodec" not in text,"numpy2":"numpy==2.0.0" in text,"sdpa":"sdpa" in text.lower()}
def assign_devices(devices):
    arms=[d for d in devices if "ttyACM" in d]; cams=[d for d in devices if "video" in d]
    if len(arms)<2: raise ValueError("需要 leader 與 follower 兩支手臂")
    return {"TELEOP_PORT":arms[0],"ROBOT_PORT":arms[1],"CAMERA_GRIPPER":0,"CAMERA_EXTERNAL":2 if len(cams)>1 else 0}
if __name__=="__main__":
    sample="RUN pip install torchcodec numpy==1.26.0 triton==3.3.1"
    patched=patch_dockerfile(sample); print(patched); print(check_patched(patched))
    print(assign_devices(["/dev/ttyACM0","/dev/ttyACM1","/dev/video0","/dev/video2"]))
