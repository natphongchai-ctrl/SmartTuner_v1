#!/usr/bin/env python3
"""สร้าง www/ จาก src/tuner.html + xdf/*.xdf   (รันซ้ำทุกครั้งที่แก้หน้าจูน หรือเพิ่ม XDF)"""
import os, re, json, shutil
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
www = os.path.join(root, "www"); shutil.rmtree(www, ignore_errors=True); os.makedirs(os.path.join(www, "xdf"))
shutil.copy(os.path.join(root, "src", "tuner.html"), os.path.join(www, "index.html"))
lst = []
for f in sorted(os.listdir(os.path.join(root, "xdf"))):
    if f.lower().endswith(".xdf"):
        shutil.copy(os.path.join(root, "xdf", f), os.path.join(www, "xdf"))
        lst.append({"file": f, "name": " ".join(re.sub(r"^38770-", "", f[:-4]).split())})
with open(os.path.join(www, "xdf", "index.json"), "w", encoding="utf-8") as o:
    json.dump(lst, o, ensure_ascii=False, indent=1)
print("www/ พร้อมแล้ว, XDF", len(lst), "ไฟล์")
