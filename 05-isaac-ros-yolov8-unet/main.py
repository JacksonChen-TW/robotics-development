def make_image(w=32,h=24):
    img=[[0]*w for _ in range(h)]
    for y in range(6,14):
        for x in range(10,20): img[y][x]=200
    return img
def detect(img,thr=100):
    pts=[(x,y) for y,row in enumerate(img) for x,v in enumerate(row) if v>thr]
    if not pts: return []
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    return [{"label":"object","bbox":[min(xs),min(ys),max(xs),max(ys)],"score":0.95}]
def segment(img,thr=100):
    return [[1 if v>thr else 0 for v in row] for row in img]
def remap(topic):
    return {"/image_raw":"/image_rect","/camera_info":"/camera_info_rect"}.get(topic,topic)
if __name__=="__main__":
    img=make_image(); print("detections:",detect(img))
    mask=segment(img); print("mask pixels:",sum(sum(r) for r in mask)); print(remap("/image_raw"))
