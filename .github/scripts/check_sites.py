#!/usr/bin/env python3
"""學期網站 repo（cld-sites-<學期>）的自動檢查。GitHub Actions 每次推 draft 或 main 都會跑；本機也能跑。
正本在總部 repo 的 tools/ci/check_sites.py；學期 repo 的 .github/scripts/check_sites.py 是複本，要改先改正本。

usage: python3 check_sites.py [REPO_ROOT] [--branch draft|main]

檢查項目（任何一項 ❌ 就以錯誤結束，Actions 會標紅並寄信；⚠️ 只提醒）：
  1. README 網站表格和資料夾對得上，表格的網站名稱和網頁標題相同（版號沒跟著改會抓到）
  2. 現役網站（未列入 對齊豁免.json）：用這學期考前小窩 kit/ 的 validate.py 檢查內嵌的 data.json、
     用 align_check.py 檢查模板與提示詞和 kit 一致，且有 Firebase 設定（Pages 版靠它登入同步）
     模板對齊（align_check）在 main 是 ❌、在 draft 只是 ⚠️（2026-12-12 決定）：
       要試做新模板就只推 draft，確認效果後再整批重 build 推 main
     根目錄可放「對齊豁免.json」（{"資料夾名": "原因"}）讓長期維持舊版或不跟新模板走的網站
       略過現行 kit 檢查（validate、align_check、Firebase），原因留空會 ❌
  3. 考前小窩：data.json 是合法 JSON、兩個版本都在、每個 pages 連結指到的資料夾都存在、kit 的檔案齊全
  4. 公開 repo 不放私人東西：不能有 firebase-config.json、交接、handoff、.env，也不能有 token 或私鑰
"""
import glob, html as htmllib, json, os, re, shutil, subprocess, sys, tempfile

A = sys.argv[1:]
BRANCH = os.environ.get('GITHUB_REF_NAME', '')
if '--branch' in A:
    i = A.index('--branch'); BRANCH = A[i + 1]; del A[i:i + 2]
ROOT = os.path.abspath(A[0] if A else '.')
ERR, WARN, OK = [], [], []
EXEMPT = {}
KIND = {'quiz': 'exam-quiz-site', 'review': 'interactive-review-site', 'drill': 'image-id-drill-site',
        'atlas': 'image-id-drill-site'}


def bad(msg, detail=''):
    ERR.append(msg); print('❌ ' + msg)
    if detail:
        print('   ' + detail.strip().replace('\n', '\n   ')[-2000:])


def warn(msg):
    WARN.append(msg); print('⚠️ ' + msg)


def good(msg):
    OK.append(msg); print('✅ ' + msg)


def rd(f):
    return open(f, encoding='utf-8').read()


print('檢查 %s（分支：%s）\n' % (os.path.basename(ROOT), BRANCH or '未指定'))
hubs = sorted(d for d in glob.glob(os.path.join(ROOT, 'study-hub-site-*')) if os.path.isdir(d))
hub = hubs[-1] if hubs else None
sites = sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(ROOT, '*', 'index.html'))
               if not os.path.basename(os.path.dirname(f)).startswith('study-hub-site-'))

# 1. README 表格
readme = os.path.join(ROOT, 'README.md')
if not os.path.exists(readme):
    bad('沒有 README.md')
else:
    listed = re.findall(r'^\|\s*`([^`/]+)/`\s*\|', rd(readme), re.M)
    listed = [x for x in listed if not x.startswith('study-hub-site-')]
    gone = [x for x in listed if x not in sites]
    extra = [x for x in sites if x not in listed]
    if gone:
        # main 只放已上架的網站，README 可能先列了還在 draft 的網站
        (warn if BRANCH == 'main' else bad)('README 表格列了但資料夾不存在：' + '、'.join(gone))
    if extra:
        bad('有網站資料夾但 README 表格沒列：' + '、'.join(extra))
    if not gone and not extra:
        good('README 表格和 %d 個網站資料夾對得上' % len(sites))
    named = dict(re.findall(r'^\|\s*`([^`/]+)/`\s*\|(?:[^|\n]*\|){2}\s*([^|\n]+?)\s*\|', rd(readme), re.M))
    off = []
    for s in sites:
        t = re.search(r'<title>(.*?)</title>', rd(os.path.join(ROOT, s, 'index.html')), re.S)
        t = htmllib.unescape(t.group(1)).strip() if t else '（沒有標題）'
        if s in named and t != named[s]:
            off.append('%s：網頁標題「%s」，README 寫「%s」' % (s, t, named[s]))
    if off:
        bad('README 的網站名稱和網頁標題不同', '\n'.join(off))
    else:
        good('README 的網站名稱都和網頁標題相同')

# 對齊豁免清單：{"資料夾名": "原因"}，讓長期維持舊版或不跟新模板走的網站略過現行 kit 檢查
ex = os.path.join(ROOT, '對齊豁免.json')
if os.path.isfile(ex):
    try:
        raw = json.load(open(ex, encoding='utf-8'))
        if not isinstance(raw, dict):
            bad('對齊豁免.json 必須是 JSON 物件（{"資料夾名": "原因"}）')
        else:
            for kk, vv in raw.items():
                if not isinstance(vv, str) or not vv.strip():
                    bad('對齊豁免.json 的「%s」沒寫原因，每一筆都要寫為什麼豁免' % kk)
                else:
                    EXEMPT[kk] = vv.strip()
    except ValueError as e:
        bad('對齊豁免.json 不是合法 JSON：%s' % e)
ghost = [k for k in sorted(EXEMPT) if k not in sites]
if ghost:
    warn('對齊豁免.json 列了不存在的網站資料夾：' + '、'.join(ghost))

# 2. 網站
tmp = tempfile.mkdtemp()
try:
    kitdir = os.path.join(hub, 'kit') if hub else None
    if not kitdir or not os.path.isdir(kitdir):
        bad('找不到考前小窩的 kit/，無法檢查網站')
    else:
        # kit 裡的腳本是 .py.txt（給網頁下載用），複製一份成 .py 才能跑
        for k in set(KIND.values()):
            for f in glob.glob(os.path.join(kitdir, k, 'scripts', '*.py.txt')):
                dst = os.path.join(tmp, k, os.path.basename(f)[:-4])
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(f, dst)
        exempted = []
        for s in sites:
            if s in EXEMPT:
                exempted.append('%s（%s）' % (s, EXEMPT[s])); continue
            m = re.search(r'-(quiz|review|drill|atlas)$', s)
            if not m:
                bad('%s：資料夾名要以 -quiz／-review／-drill／-atlas 結尾，才知道是哪種網站' % s); continue
            page = os.path.join(ROOT, s, 'index.html')
            html = rd(page)
            # 用哪一套模板以網站資料的 schema 為準（例：看圖作答的 -quiz 用認圖片模板），沒寫才看資料夾名
            sc = re.search(r'<script id="site-data" type="application/json">\s*\{\s*"schema"\s*:\s*"([\w-]+)/', html)
            k = sc.group(1) if sc and sc.group(1) in KIND.values() else KIND[m.group(1)]
            probs = []
            d = re.search(r'<script id="site-data" type="application/json">(.*?)</script>', html, re.S)
            if not d:
                probs.append('找不到 <script id="site-data">（舊模板？）')
            else:
                try:
                    data = json.loads(d.group(1))
                    dp = os.path.join(tmp, s + '.json')
                    json.dump(data, open(dp, 'w', encoding='utf-8'), ensure_ascii=False)
                    r = subprocess.run([sys.executable, os.path.join(tmp, k, 'validate.py'), dp],
                                       capture_output=True, text=True)
                    if r.returncode:
                        probs.append('validate.py 沒過：\n' + (r.stdout + r.stderr).strip())
                except ValueError as e:
                    probs.append('內嵌的 data.json 不是合法 JSON：%s' % e)
            softs = []
            r = subprocess.run([sys.executable, os.path.join(tmp, k, 'align_check.py'), page, os.path.join(kitdir, k)],
                               capture_output=True, text=True)
            if r.returncode:
                detail = 'align_check 沒對齊：\n' + (r.stdout + r.stderr).strip()
                # main（上架）必須全站同一份模板；draft 允許單站先試做，只提醒
                (probs if BRANCH == 'main' else softs).append(detail)
            fb = re.search(r'<script id="fb-config" type="application/json">(.*?)</script>', html, re.S)
            if not fb or fb.group(1).strip() == 'null':
                probs.append('沒有 Firebase 設定（Pages 版不能登入同步）：build 時要在正本 repo 裡跑，或加 --firebase')
            if probs:
                bad('%s（%s）' % (s, k), '\n'.join(probs))
            elif softs:
                warn('%s（%s）模板和 kit 不一致，draft 先放行；推 main 前要整批重 build' % (s, k))
                print('   ' + '\n'.join(softs).strip().replace('\n', '\n   ')[-2000:])
            else:
                good('%s：資料通過、和 kit 對齊、有 Firebase 設定' % s)
        if exempted:
            print('ℹ️ 對齊豁免.json 略過現行 kit 檢查（%d 站）：%s' % (len(exempted), '、'.join(exempted)))
finally:
    shutil.rmtree(tmp, ignore_errors=True)

# 3. 考前小窩
if not hub:
    bad('找不到考前小窩資料夾 study-hub-site-<學期>/')
else:
    name = os.path.basename(hub)
    probs = []
    for f in ('index.html', 'index-claude.html', 'data.json', 'theme.css', 'kit/manifest.json'):
        if not os.path.exists(os.path.join(hub, f)):
            probs.append('缺 ' + f)
    try:
        D = json.loads(rd(os.path.join(hub, 'data.json')))
        for sub in D.get('subjects') or []:
            for row in sub.get('rows') or []:
                for l in row.get('links') or []:
                    pg = (l.get('pages') or '').split('#')[0].split('?')[0]
                    if pg and not re.match(r'https?://', pg) and \
                            not os.path.exists(os.path.join(ROOT, pg.rstrip('/'), 'index.html')):
                        probs.append('%s「%s」的 pages 連結 %s 指到不存在的網站' % (sub.get('name', '?'), l.get('label', '?'), pg))
    except (OSError, ValueError) as e:
        probs.append('data.json 讀不了：%s' % e)
    try:
        man = json.loads(rd(os.path.join(hub, 'kit', 'manifest.json')))
        for k, v in (man.get('kits') or {}).items():
            for f in v.get('files') or []:
                if not os.path.exists(os.path.join(hub, 'kit', k, f)):
                    probs.append('kit/manifest.json 列了 %s/%s 但檔案不存在' % (k, f))
    except (OSError, ValueError) as e:
        probs.append('kit/manifest.json 讀不了：%s' % e)
    if probs:
        bad(name, '\n'.join(probs))
    else:
        good('%s：兩個版本都在、pages 連結都指到存在的網站、kit 檔案齊全' % name)

# 4. 公開 repo 的私人東西
FORBID = re.compile(r'(firebase-config\.json|交接|handoff|(^|/)\.env)', re.I)
SECRET = re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|-----BEGIN [A-Z ]*PRIVATE KEY-----')
names, hits = [], []
for dirpath, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d != '.git']
    for fn in files:
        f = os.path.join(dirpath, fn)
        rel = os.path.relpath(f, ROOT)
        if FORBID.search(rel):
            names.append(rel)
        if fn.endswith(('.html', '.json', '.md', '.css', '.txt', '.js', '.yml', '.py')):
            try:
                if SECRET.search(rd(f)):
                    hits.append(rel)
            except (UnicodeDecodeError, OSError):
                pass
if names:
    bad('公開 repo 不能放這些檔案（交接、Firebase 設定檔等放總部私人 repo）', '\n'.join(names))
if hits:
    bad('檔案裡有像 token 或私鑰的字串，請移除並到 GitHub 撤銷那組 token', '\n'.join(hits))
if not names and not hits:
    good('沒有私人檔案、token 或私鑰')

print('\n結果：%d 項通過，%d 項錯誤，%d 項提醒' % (len(OK), len(ERR), len(WARN)))
sys.exit(1 if ERR else 0)
