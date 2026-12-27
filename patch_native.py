#!/usr/bin/env python3
"""ปรับโปรเจกต์ Android ที่ `npx cap add android` สร้างให้ : บังคับแนวนอน, อนุญาตต่อเกจใน LAN (http/ws), ไอคอน"""
import os, re, sys, glob, shutil
here = os.path.dirname(os.path.abspath(__file__))

def patch_android():
    p = os.path.join(here, "android", "app", "src", "main", "AndroidManifest.xml")
    if not os.path.exists(p): print("ข้าม Android (ยังไม่มีโฟลเดอร์ android)"); return
    s = open(p, encoding="utf-8").read(); o = s
    for perm in ("ACCESS_NETWORK_STATE", "ACCESS_WIFI_STATE", "WAKE_LOCK"):
        tag = '<uses-permission android:name="android.permission.%s" />' % perm
        if tag not in s: s = s.replace("</manifest>", "    %s\n</manifest>" % tag)
    if "android:usesCleartextTraffic" not in s: s = s.replace("<application", '<application android:usesCleartextTraffic="true"', 1)
    if "android:screenOrientation" not in s: s = s.replace("<activity", '<activity android:screenOrientation="sensorLandscape"', 1)
    if s != o: open(p, "w", encoding="utf-8").write(s)
    print("Android: ok")

def patch_android_logo():
    """ไอคอนแอป + หน้าเปิดแอป เป็นโลโก้ (รูปอยู่ใน mobile/native-res)"""
    res = os.path.join(here, "android", "app", "src", "main", "res")
    if not os.path.isdir(res): return
    art = os.path.join(here, "native-res")
    for d in glob.glob(os.path.join(art, "mipmap-*")):
        shutil.copytree(d, os.path.join(res, os.path.basename(d)), dirs_exist_ok=True)
    for p in glob.glob(os.path.join(res, "drawable*", "splash.png")):
        shutil.copy(os.path.join(art, "splash.png"), p)
    def sub(rel, pat, rep):
        p = os.path.join(res, "values", rel)
        if not os.path.exists(p): return
        s = open(p, encoding="utf-8").read()
        if rep not in s: open(p, "w", encoding="utf-8").write(re.sub(pat, lambda m: rep if not m.groups() else m.group(1) + rep, s, count=1))
    sub("ic_launcher_background.xml", r"#[0-9A-Fa-f]{6,8}", "#000000")
    sub("styles.xml", r'(name="AppTheme.NoActionBarLaunch"[^>]*>)', '<item name="windowSplashScreenBackground">#000000</item>')
    print("Android logo: ok")

patch_android(); patch_android_logo()
