# -*- coding: utf-8 -*-
"""v1.1：以已發布的 v1.0 data.json（data_v10.json）為底，加入 items_v11.py 的新題目，輸出 out/data.json。
舊題目的 id、內容一律不動；新題 id 往後加。"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from items_v11 import D43, L08, NEW_DX, NEW_OPT, NEW_ZH

d = json.load(open("data_v10.json"))
dims_new = json.load(open("out/dims_v11.json"))
masked = json.load(open("out/masked_v11.json"))
items = d["items"]
# D44 為準的必考診斷（v1.0 的必考：D44 洩題、44 屆考過、D44 n11 老師說重要、考古三次以上）
MUSTDX = {v["n"] for v in items.values() if v.get("must")}

# 舊題目裡：考卷寫法的選項 → 干擾說明、正解選項 → 診斷名稱
EXP, OPT2N = {}, {}
for k, v in items.items():
    mc = v["mc"]
    for i, (o, e) in enumerate(zip(mc["o"], mc["e"])):
        if mc.get("leak"):
            continue
        if i == mc["a"]:
            OPT2N.setdefault(o, v["n"])
        else:
            EXP.setdefault(o, e)
EXP.update({k: f"{k}（{NEW_ZH[k]}）：{v}" for k, v in NEW_OPT.items()})
OPT2N.update({k: k for k in NEW_DX})
OPT2N.setdefault("Aortic dissection", "Aortic dissection")

# 診斷名稱 → (中文, 看片重點, 鑑別)：取該診斷第一題的內容（f 的第一條是那張圖自己的說明，去掉）
BASE = {}
for v in items.values():
    if v["n"] not in BASE:
        BASE[v["n"]] = (v["z"], v["f"][1:], v["c"])
for k, (zh, f, c, _) in NEW_DX.items():
    if f:
        BASE[k] = (zh, f, c)


def zh_of(opt):
    e = EXP.get(opt, "")
    m = re.match(re.escape(opt) + r"（(.+?)）：", e)
    if m:
        return m.group(1)
    return BASE[OPT2N[opt]][0]


SRC = {"d43n08": "D43 共筆 n08", "d43n09": "D43 共筆 n09", "d43n10": "D43 共筆 n10", "d43n11": "D43 共筆 n11",
       "d43n12": "D43 共筆 n12", "d43n13": "D43 共筆 n13"}
new_ids = []
for n, it in enumerate(D43 + L08):
    k = it["id"]
    opt = it["dx"]
    name = OPT2N[opt]
    zh, f, c = BASE[name]
    src = SRC[it["note_src"]] if "note_src" in it else "L08"
    p = it.get("p", it.get("page"))
    pos = (n * 3 + 1) % 4
    opts, exps = [None] * 4, [None] * 4
    opts[pos] = opt
    exps[pos] = f"正確：{opt}（{zh_of(opt) if opt in EXP else zh}）。{it['note']}（{src} p.{p}）。"
    rest = [q for q in range(4) if q != pos]
    assert len(set(it["dis"])) == 3 and opt not in it["dis"], k
    for q, dk in zip(rest, it["dis"]):
        if dk not in EXP:
            raise SystemExit(f"{k}：干擾選項 {dk} 沒有說明")
        opts[q] = dk
        exps[q] = EXP[dk]
    o = {"n": name, "z": zh, "img": k + ("m" if masked[k] else ""), "p": p,
         "f": [it["note"]] + f, "c": c, "mc": {"o": opts, "a": pos, "e": exps}}
    if masked[k]:
        o["orig"] = k
    if "note_src" in it:
        lab = f"圖片來源：{src} p.{p}"
        if name in MUSTDX:          # 同診斷在 D44 有洩題／考古／必考
            o["must"] = lab
        else:
            o["warn"] = lab
    items[k] = o
    new_ids.append(k)

d["dims"].update(dims_new)

# 呼吸 rp11–rp16（玻片總整，同樣是那四片）也套用 D43 n10「以下四片會考」
for k in ["rp11", "rp12", "rp13", "rp14", "rp15", "rp16"]:
    if not items[k].get("must"):
        items[k]["must"] = "圖片來源：期末玻片總整"

# 章節：新題放在同診斷的舊題後面；造血改成 L08 在前
for ch in d["chapters"]:
    cid = ch["id"]
    adds = [k for k in new_ids if k[:2] == cid]
    if cid == "hm":
        ch["items"] = [k for k in adds] + ch["items"]
        continue
    order = list(ch["items"])
    for k in adds:
        same = [i for i, x in enumerate(order) if items[x]["n"] == items[k]["n"]]
        if same:
            order.insert(same[-1] + 1, k)
        else:
            order.append(k)
    ch["items"] = order

PG = {
    "cv": ("L07（2026/11/09）＋共筆 n07（D44）＋共筆 n08（D43）",
           "今年講義 L07 是理論講義、沒有列玻片。共筆 n07（D44，廖哲琦老師，和今年同一位）只有五題洩題，五題都在這裡；看片的圖另外從 D43 共筆 n08（張凱博老師）補：血管瘤、血管肉瘤、主動脈剝離（D43 的心肌梗塞那張和 D44 衝突，以 D44 為準沒有收）。"),
    "hm": ("L08（2026/11/16）＋共筆 n08（D44）",
           "今年換成張凱博老師，以講義 L08 的 14 片（DC01–DC14）為主，其中卡斯特曼病、胃 MALT 淋巴瘤、漿細胞瘤、急性淋巴母細胞白血病、原發性血小板增多症是往年沒有的；後面再接 D44 共筆（江宜平老師）的舊圖。骨髓看 cellularity 與細胞成熟度，淋巴結看濾泡在不在、邊界清不清楚、細胞一不一致。"),
    "rp": ("共筆 n09（D44）＋共筆 n10（D43）＋玻片總整",
           "共筆標明「4 片全考」：軟骨瘤、隱球菌、肺鱗狀細胞癌、肺腺癌。三題洩題都在裡面。D44、D43 都是張裕煒老師，和今年同一位。"),
    "ur": ("共筆 n10（D44）＋共筆 n11（D43）＋玻片總整",
           "五題洩題全部命中 44 屆期末。腎臟腫瘤要能分透明細胞、乳突狀、嗜酸細胞瘤與血管肌肉脂肪瘤。D44 是廖哲琦老師（和今年同一位），D43 共筆 n11 是張凱博老師，圖拿來補看片。"),
    "gi": ("共筆 n11（D44）＋共筆 n12（D43）＋玻片總整",
           "老師明說肝硬化、肝細胞癌、結腸腺癌、食道鱗狀上皮癌比較重要，而且會考一題巨觀圖。D43 共筆也說老師提醒「實驗考 hepatic 有關的」。"),
    "gb": ("共筆 n12（D44）＋共筆 n13（D43）＋玻片總整",
           "44 屆連考四題（纖維腺瘤、未成熟畸胎瘤、侵犯性腺管癌、子宮頸鱗狀上皮癌），纖維腺瘤還換了不同的圖。D44 與 D43 的共筆內容幾乎一樣（同一位張慧雯老師）。"),
}
for ch in d["chapters"]:
    ch["pg"], ch["plain"] = PG[ch["id"]]

n_items = len(items)
n_must = sum(1 for v in items.values() if v.get("must"))
n_leak = sum(1 for v in items.values() if v["mc"].get("leak"))
s = d["site"]
s["version"] = "v1.1"
s["pageTitle"] = "CMU_病理實B期末跑考_1151_D45菜菜撈撈_v1.1"
s["heroLine"] = f"看圖認診斷：{{items}} 張圖、{{chapters}} 章，其中 {n_must} 張標了必考。"

d["info"] = [
    "範圍：依 115-1 病理實驗B 大綱的期末六章（心血管、造血、呼吸、腎臟泌尿、胃腸肝膽、生殖乳房），共 {items} 張圖。期末考 2026/12/21。",
    "教材：今年上課講義目前拿到 <b>L07 心血管</b>（理論講義，沒有玻片）與 <b>L08 造血</b>（14 片，造血這章以它為主）。其餘各章以 <b>D44 共筆 n07–n12</b> 為主（除了造血，各章老師都和今年相同），D44 只有考題、沒有玻片說明的部分，用 <b>D43 共筆</b>與學長姐的「期末玻片總整」補，並補上 D41、1081、43 屆、44 屆考古的原圖。",
    f"必考 {n_must} 張，只收教材明寫或使用者指定的標記，每一張都註明來源：<b>D44 共筆寫明的「期末考題答案」{n_leak} 題（使用者指定為必考）</b>、44 屆考後回憶實際考出的題目、n11 老師明說重要的四張、跨三屆以上重複出現的診斷；這些診斷在 D43 共筆或玻片總整裡的其他圖也一起標必考，標記只寫圖片來源。必考以 D44 共筆為準。<b>沒被標到的一樣可能考。</b>",
    "洩題的題目：題幹與四個選項完全照共筆原文，沒有加中文、沒有打亂順序。",
    "其餘題目的干擾選項與逐選項詳解是我自己編的，<b>沒有老師審閱</b>，詳解裡超出教材的推論請自己對照課本。",
    "作答前的圖遮掉了看片軟體燒在圖上的文字標籤與註記線（用鄰近組織填補再羽化），答完會換回有標註的原圖。L08 的圖直接用講義內嵌的原始切片圖（本來就沒有標註）。少數圖的遮痕看得出來是一條模糊帶，那就是標籤原本的位置；只標構造名稱、不會洩答案的框線與字有些沒有遮。",
    "圖片來源：洩題與考古的原圖直接取自該份 PDF；玻片圖取自講義 L08、「期末玻片總整」、D44 與 D43 共筆。正常對照圖與講義的簡介頁（臨床照片、示意圖）沒有出題。",
    "進度存在這台裝置的瀏覽器，也會存到你的帳號，換裝置會同步。",
]
d["keyNote"] = ("必考標記只收教材明寫或考古實際考出的，每張都寫了來源；D44 共筆的期末考題答案全部列為必考。"
                "今年講義 L09–L12 還沒拿到，標記之後會再更新；<b>沒被標到的一樣可能考</b>。")
d["mnemonics"].append({"id": "mn8", "ch": "hm", "after": "hm41", "topic": "淋巴結七片（L08 DC01–DC07）",
                       "mn": "「卡斯殼厚心小、反應大小不一、MALT 吃胃、漿瘤一片、濾泡擠一起、大 B 沒濾泡、何杰金一堆配角」",
                       "ans": "卡斯特曼：==生發中心小、殼層厚、洋蔥皮==；反應性：濾泡==大小形狀差很大==、有==易染體巨噬細胞==；MALT：胃黏膜被==淋巴球整片取代==；漿細胞瘤：整片==核偏一邊==的漿細胞；濾泡性：結節==一顆緊靠一顆、大小接近==；DLBCL：==完全沒有濾泡==、大細胞；何杰金：==膠原帶分隔結節＋腔隙細胞==，背景是反應性細胞"})
d["mnemonics"].append({"id": "mn9", "ch": "hm", "after": "hm63", "topic": "骨髓七片（L08 DC08–DC14）看脂肪",
                       "mn": "「正常一半油、急性沒油、CML 剩小洞、ET 油還在但巨核大、骨髓瘤油還在但一片漿」",
                       "ans": "正常：脂肪與造血細胞==約 1:1==；AML／ALL：==幾乎沒有脂肪==、整片母細胞（ALL 細胞質更少）；CML：==脂肪只剩小洞==、各階段顆粒球；CLL：一片==小淋巴球==；ET：脂肪還多、==巨大巨核細胞==增加；骨髓瘤：脂肪還多、一塊==整片漿細胞=="})

os.makedirs("out", exist_ok=True)
json.dump(d, open("out/data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(f"items={n_items} new={len(new_ids)} must={n_must} leak={n_leak}")
print(Counter(k[:2] for k in items))
print("新題正解位置:", Counter(items[k]["mc"]["a"] for k in new_ids))
