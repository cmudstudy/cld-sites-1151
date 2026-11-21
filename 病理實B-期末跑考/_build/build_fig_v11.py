# -*- coding: utf-8 -*-
"""v1.1 新增圖片：D43 共筆（ex/d43nXX/i-PPP-NNN.jpg）與今年講義 L08（l08out/pXX_o/_m.jpg）。
輸出 fig/<id>.jpg（原圖）與 fig/<id>m.jpg（遮標註版，有遮到才有），寫 out/dims_v11.json、out/masked_v11.json。
"""
import json, os, sys, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mask import process
from items_v11 import D43, L08

os.makedirs("fig", exist_ok=True); os.makedirs("out", exist_ok=True)
dims, masked = {}, {}
MAXW = 1000


def save(im, path):
    h, w = im.shape[:2]
    if w > MAXW:
        im = cv2.resize(im, (MAXW, round(h * MAXW / w)), interpolation=cv2.INTER_AREA)
    cv2.imwrite(path, im, [cv2.IMWRITE_JPEG_QUALITY, 82])
    return [im.shape[1], im.shape[0]]


for it in D43:
    k = it["id"]
    if it.get("cand"):  # 傍晚加的圖：cand/ 已用 mask.py＋textbox.py 處理好
        im = cv2.imread(f"cand/{it['cand']}.jpg")
        dims[k] = save(im, f"fig/{k}.jpg")
        dims[k + "m"] = save(cv2.imread(f"cand/{it['cand']}m.jpg"), f"fig/{k}m.jpg")
        masked[k] = True
        continue
    src = f"ex/{it['note_src']}/i-{it['img']}.jpg"
    dims[k] = save(cv2.imread(src), f"fig/{k}.jpg")
    frac = process(f"fig/{k}.jpg", f"fig/{k}m.jpg", red=it.get("red", False), text=True,
                   dark=it.get("dark", False))
    masked[k] = frac > 0
    if masked[k]:
        dims[k + "m"] = dims[k]

for it in L08:
    k, p = it["id"], it["page"]
    dims[k] = save(cv2.imread(f"l08out/p{p:02d}_o.jpg"), f"fig/{k}.jpg")
    dims[k + "m"] = save(cv2.imread(f"l08out/p{p:02d}_m.jpg"), f"fig/{k}m.jpg")
    masked[k] = True

json.dump(dims, open("out/dims_v11.json", "w"))
json.dump(masked, open("out/masked_v11.json", "w"))
print(len(D43), len(L08), sum(masked.values()))
