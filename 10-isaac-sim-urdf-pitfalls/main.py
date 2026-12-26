import xml.etree.ElementTree as ET
SAMPLE="""<robot name="demo"><link name="base"><inertial><mass value="1.0"/><inertia ixx="0.01" iyy="0.01" izz="0.01"/></inertial><collision><geometry><box size="0.2 0.2 0.1"/></geometry></collision></link><link name="arm"><inertial><mass value="0.5"/><inertia ixx="0.005" iyy="0.005" izz="0.005"/></inertial><collision><geometry><cylinder radius="0.03" length="0.3"/></geometry></collision></link><joint name="shoulder" type="revolute"><parent link="base"/><child link="arm"/><axis xyz="0 0 1"/><limit lower="-1.57" upper="1.57"/></joint></robot>"""
def check_urdf(xml_text,expected_height_m=None):
    root=ET.fromstring(xml_text); issues=[]
    links={l.get("name") for l in root.findall("link")}
    for link in root.findall("link"):
        mass=link.find("./inertial/mass")
        if mass is None or float(mass.get("value",0))<=0: issues.append(f"{link.get('name')}: 質量缺失或非正")
        if link.find("collision") is None: issues.append(f"{link.get('name')}: 缺 collision")
    for j in root.findall("joint"):
        if j.find("axis") is None and j.get("type") in ("revolute","continuous","prismatic"): issues.append(f"{j.get('name')}: 缺 axis")
        for tag in ("parent","child"):
            el=j.find(tag)
            if el is None or el.get("link") not in links: issues.append(f"{j.get('name')}: {tag} link 不存在")
        lim=j.find("limit")
        if j.get("type")=="revolute" and lim is None: issues.append(f"{j.get('name')}: 缺 limit")
    return issues
if __name__=="__main__":
    print("issues:",check_urdf(SAMPLE))
    print("bad:",check_urdf('<robot><link name="a"/><joint name="j" type="revolute"><parent link="a"/><child link="missing"/></joint></robot>'))
