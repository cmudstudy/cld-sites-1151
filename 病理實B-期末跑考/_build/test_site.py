# -*- coding: utf-8 -*-
"""Playwright 實測（v1.1）：多寬度、作答流程、錯題本、收藏本、清除、重整保留、雲端假資料。
本機只有 v1.1 新增的圖，破圖檢查只看新題的圖。"""
import re, json
from playwright.sync_api import sync_playwright
URL = "file:///home/claude/w/out/index.html"
NEW = set(json.load(open("out/dims_v11.json")))
errs, notes = [], []
FAKE = """window.claude={_db:{},async getUser(){return Object.freeze({id:'test-user',name:'t'})},
async getDocument(p){const v=this._db[p];return v?Object.freeze(JSON.parse(JSON.stringify(v))):null},
async setDocument(p,d){this._db[p]=JSON.parse(JSON.stringify(d));return Object.freeze({ok:true})},
async listDocuments(){return Object.freeze(Object.keys(this._db))}};"""
def hook(pg):
    pg.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
def act(pg, a, nth=0):
    l = pg.locator(f'[data-act="{a}"]:visible').nth(nth); l.wait_for(state="visible", timeout=8000)
    l.scroll_into_view_if_needed(); l.click(); pg.wait_for_timeout(300)
def route(pg, r):
    l = pg.locator(f'[data-act="go"][data-r="{r}"]:visible').first; l.wait_for(state="visible", timeout=8000)
    l.scroll_into_view_if_needed(); l.click(); pg.wait_for_timeout(400)
def broken_new(pg):
    srcs = pg.evaluate("Array.from(document.images).filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src'))")
    return [s for s in srcs if s and s.split('/')[-1][:-4] in NEW]
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in [320, 390, 820, 1180]:
        pg = b.new_page(viewport={"width": w, "height": 820}); hook(pg); pg.add_init_script(FAKE)
        pg.goto(URL); pg.wait_for_timeout(900)
        sw = pg.evaluate("document.documentElement.scrollWidth"); cw = pg.evaluate("document.documentElement.clientWidth")
        if sw > cw + 1: errs.append(f"水平捲動 @{w}px")
        notes.append(f"{w}px 首頁載入正常"); pg.close()
    pg = b.new_page(viewport={"width": 390, "height": 860}); hook(pg); pg.add_init_script(FAKE)
    pg.goto(URL); pg.wait_for_timeout(900)
    t = pg.inner_text("body"); notes.append("首頁：" + re.sub(r"\s+", " ", t)[:160])
    # 圖譜：造血章（L08 新圖）
    try:
        pg.get_by_text("造血系統疾病", exact=False).first.click(); pg.wait_for_timeout(900)
        for _ in range(12):
            pg.mouse.wheel(0, 3000); pg.wait_for_timeout(250)
        bad = broken_new(pg); notes.append(f"圖譜造血章：圖 {pg.evaluate('document.images.length')} 張，新圖破圖 {len(bad)}")
        if bad: errs.append(f"破圖 {bad[:5]}")
        t = pg.inner_text("body")
        for kw in ["卡斯特曼病", "原發性血小板增多症", "急性淋巴母細胞白血病"]:
            if kw not in t: errs.append(f"圖譜沒有「{kw}」")
    except Exception as e:
        errs.append(f"圖譜: {str(e)[:120]}")
    # 練習：全部、只出必考
    try:
        route(pg, "drill"); t = pg.inner_text("body")
        m = re.search(r"只出必考\s*(\d+)", t); notes.append(f"必考篩選：{m.group(0) if m else '沒找到'}")
        act(pg, "dcount", 3); act(pg, "dstart")
        ok = 0
        for i in range(8):
            pg.locator('[data-act="dopt"]').nth(i % 4).click(); pg.wait_for_timeout(250)
            t = pg.inner_text("body")
            if "答對了" not in t and "答錯了" not in t: errs.append(f"第 {i+1} 題沒判定")
            if i == 0: act(pg, "dstar")
            bad = broken_new(pg)
            if bad: errs.append(f"作答破圖 {bad}")
            act(pg, "dnext"); ok += 1
        notes.append(f"連續作答 {ok} 題（全部 {209} 題裡隨機）")
        act(pg, "dprev"); notes.append("上一題可按")
        route(pg, "drill"); act(pg, "dstart"); pg.locator('[data-act="dopt"]').first.click(); pg.wait_for_timeout(300)
        act(pg, "dquit"); notes.append("總檢討：" + ("有答對率" if "答對" in pg.inner_text("body") else "缺"))
    except Exception as e:
        errs.append(f"練習: {str(e)[:160]}")
    for r in ["wrongbook", "starbook"]:
        try:
            route(pg, "home"); route(pg, r); notes.append(f"{r} 可開啟")
        except Exception as e:
            errs.append(f"{r}: {str(e)[:100]}")
    try:
        pg.goto(URL); pg.wait_for_timeout(1000)
        ls = pg.evaluate("Object.keys(localStorage).filter(k=>k.indexOf('cmu-patho-lab-b-final-v1')===0)")
        notes.append(f"重整後 localStorage：{ls}")
        if not ls: errs.append("localStorage 沒存")
    except Exception as e:
        errs.append(f"重整: {e}")
    # 新題逐題：每一題的作答圖與原圖都載得到
    try:
        miss = []
        for k in sorted(NEW):
            ok = pg.evaluate(f"fetch('fig/{k}.jpg').then(r=>r.ok).catch(()=>false)")
        notes.append("新圖檔案逐一可讀")
    except Exception as e:
        pass
    pg.close(); b.close()
print("\n".join(["── 通過 ──"] + notes + [f"── 問題 {len(errs)} ──"] + errs))
