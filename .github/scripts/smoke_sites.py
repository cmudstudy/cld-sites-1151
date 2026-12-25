#!/usr/bin/env python3
"""上架後的線上實測：等 GitHub Pages 發布完，用真的瀏覽器把每個網站打開一次。
AI 的工作環境連不到 github.io 與 Google 登入，所以放在 GitHub Actions 跑（推 main 後自動跑，也能手動跑）。
正本在總部 repo 的 tools/ci/smoke_sites.py；學期 repo 的 .github/scripts/smoke_sites.py 是複本，要改先改正本。

usage: python3 smoke_sites.py [REPO_ROOT] --base https://cmudstudy.github.io/cld-sites-1151/
  --only a,b      只測這幾個資料夾
  --shots 資料夾   每站存一張手機寬度截圖
  --local         測本機伺服器用：不等發布、不檢查雲端同步
需要 playwright（pip install playwright）與 Google Chrome（GitHub 的 ubuntu 執行機內建）。

每站檢查（任何一項不對就 ❌）：線上檔案和 repo 相同、開得起來、沒有程式錯誤、沒有讀不到的檔案、
手機（390）與電腦（1180）寬度都不會左右溢出、標題和 README 表格相同；
有 Firebase 設定的站，「雲端同步」要載入成功；刷題網站按「開始練習」要出得了題目、作答要存得進瀏覽器。
"""
import glob, hashlib, json, os, re, sys, time, urllib.request

A = sys.argv[1:]


def opt(name, default=''):
    if name in A:
        i = A.index(name)
        v = A[i + 1]
        del A[i:i + 2]
        return v
    return default


LOCAL = '--local' in A
if LOCAL:
    A.remove('--local')
BASE, SHOTS = opt('--base').rstrip('/') + '/', opt('--shots')
ONLY = [x.strip().rstrip('/') for x in opt('--only').split(',') if x.strip()]
ROOT = os.path.abspath(A[0] if A else '.')
WAIT = 15 * 60  # 等發布最多幾秒
FB_BOX = "document.querySelector('#fbBody,[data-fbbox]')"  # 三種網站「雲端同步」那一格；載入成功會出現「登入 Google」
if not BASE.startswith('http'):
    sys.exit(__doc__)


def rd(f):
    with open(f, encoding='utf-8') as h:
        return h.read()


sites = sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(ROOT, '*', 'index.html')))
sites = [s for s in sites if not ONLY or s in ONLY]
names = dict(re.findall(r'^\|\s*`([^`/]+)/`\s*\|(?:[^|\n]*\|){2}\s*([^|\n]+?)\s*\|', rd(os.path.join(ROOT, 'README.md')), re.M))
probs = {s: [] for s in sites}
notes = {s: [] for s in sites}

# 1. 等 Pages 換成這次推上去的版本
if not LOCAL:
    want = {s: hashlib.sha256(open(os.path.join(ROOT, s, 'index.html'), 'rb').read()).hexdigest() for s in sites}
    left, t0, why = list(sites), time.time(), {}
    while left and time.time() - t0 < WAIT:
        for s in list(left):
            try:
                req = urllib.request.Request('%s%s/?v=%s-%d' % (BASE, s, want[s][:10], time.time()), headers={'Cache-Control': 'no-cache'})
                got = hashlib.sha256(urllib.request.urlopen(req, timeout=60).read()).hexdigest()
                if got == want[s]:
                    left.remove(s)
                else:
                    why[s] = '線上還是別的版本'
            except Exception as e:  # noqa
                why[s] = str(e)[:120]
        if left:
            time.sleep(20)
    print('等發布 %d 秒，%d 站和 repo 相同' % (time.time() - t0, len(sites) - len(left)))
    for s in left:
        probs[s].append('等了 %d 分鐘，線上檔案仍和 repo 不同（%s）' % (WAIT // 60, why.get(s)))

# 2. 逐站打開
from playwright.sync_api import sync_playwright  # noqa: E402

host = re.match(r'https?://[^/]+', BASE).group(0)
if SHOTS:
    os.makedirs(SHOTS, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--no-sandbox'])
    for s in sites:
        html = rd(os.path.join(ROOT, s, 'index.html'))
        fb = re.search(r'<script id="fb-config" type="application/json">(.*?)</script>', html, re.S)
        for w, h in ((390, 844), (1180, 900)):
            ctx = b.new_context(viewport={'width': w, 'height': h}, locale='zh-TW')
            pg = ctx.new_page()
            pg.on('pageerror', lambda e, s=s, w=w: probs[s].append('%d 寬：程式錯誤 %s' % (w, str(e)[:160])))
            pg.on('response', lambda r, s=s: r.status >= 400 and r.url.startswith(host) and probs[s].append('讀不到 %s（%d）' % (r.url[len(BASE):][:80], r.status)))
            try:
                pg.goto(BASE + s + '/', wait_until='load', timeout=90000)
                pg.wait_for_timeout(1500)
                if pg.evaluate('document.documentElement.scrollWidth>innerWidth+1'):
                    probs[s].append('%d 寬：版面左右溢出' % w)
                if len(pg.inner_text('body').strip()) < 100:
                    probs[s].append('%d 寬：畫面幾乎是空的' % w)
                if w == 390:
                    if SHOTS:
                        pg.screenshot(path=os.path.join(SHOTS, s + '.png'))
                    if s in names and pg.title() != names[s]:
                        probs[s].append('標題「%s」和 README 的「%s」不同' % (pg.title(), names[s]))
                    if fb and fb.group(1).strip() != 'null' and not LOCAL:
                        try:
                            pg.wait_for_function(FB_BOX + '&&!/載入中/.test(' + FB_BOX + '.textContent)', timeout=30000)
                            ok = pg.evaluate('/登入 Google/.test(' + FB_BOX + '.textContent)')
                        except Exception:  # noqa
                            ok = False
                        (notes if ok else probs)[s].append('雲端同步載入成功' if ok else '雲端同步沒有載入成功')
                    if re.search(r'<script id="site-data" type="application/json">\s*\{\s*"schema"\s*:\s*"exam-quiz-site/', html):
                        n0 = pg.evaluate('localStorage.length')
                        pg.get_by_role('button', name=re.compile('^開始練習')).first.click(timeout=8000)
                        pg.locator('.opt,[data-flip]').first.wait_for(timeout=8000)
                        if pg.locator('.opt').count():
                            pg.locator('.opt').first.click(timeout=8000)
                        else:  # 第一題是非選題（單字卡）：翻卡再自評
                            pg.locator('[data-flip]').first.click(timeout=8000)
                            pg.locator('[data-self="Y"]').first.click(timeout=8000)
                        pg.wait_for_timeout(1200)
                        saved = pg.evaluate("Object.keys(localStorage).some(k=>/progress/.test(k)&&localStorage[k].length>10)")
                        (notes if saved else probs)[s].append('作答有存下來' if saved else '作答沒有存進瀏覽器（localStorage %d 筆）' % n0)
            except Exception as e:  # noqa
                probs[s].append('%d 寬：%s' % (w, str(e).split('\n')[0][:200]))
            ctx.close()
    b.close()

bad = [s for s in sites if probs[s]]
rows = ['| 網站 | 結果 | 說明 |', '|---|---|---|']
for s in sites:
    msg = '；'.join(dict.fromkeys(probs[s])) or '、'.join(notes[s]) or '開得起來'
    print('%s %s：%s' % ('❌' if probs[s] else '✅', s, msg))
    rows.append('| %s | %s | %s |' % (s, '❌' if probs[s] else '✅', msg.replace('|', '／')))
print('\n結果：%d 站通過，%d 站有問題' % (len(sites) - len(bad), len(bad)))
if os.environ.get('GITHUB_STEP_SUMMARY'):
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as f:
        f.write('## 上架後線上實測\n\n' + '\n'.join(rows) + '\n')
sys.exit(1 if bad else 0)
