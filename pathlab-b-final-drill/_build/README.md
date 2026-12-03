# 病理實B 期末跑考網站 — 製作紀錄與重建說明

（2026-11-21 從 claude.ai 專案「病理實B複習」的「題庫備份」搬過來合併；專案裡的備份已刪除，以這裡為準。）

## 網站
- 網址：https://claude.ai/artifact/GZjqy81BEyRtqUqsnMFU6E
- 名稱：CMU_病理實B期末跑考_1151_D45菜菜撈撈_v1.2
- 技能：`image-id-drill-site`（認圖片網站），模板取自考前小窩 `kit/image-id-drill-site/`
- 風格：米黃手帳（kit 的 `assets/themes/notebook.css`，未改色）
- 功能：圖譜＋練習（只有選擇題，沒有單字卡）；沒有做 A4 列印 PDF
- 網站已公開分享，capabilities `{db:{}, user:{}, downloads:{}}`

## 這個資料夾以外的東西在哪
| 東西 | 位置 |
|---|---|
| 網站本體 | `../index.html` |
| 網站內容正本（data.json） | 內嵌在 `../index.html` 的 `<script id="site-data" type="application/json">`（2026-11-21 比對過，和最後一版 data.json 完全相同，218 題） |
| 全部圖片 | `../fig/`：`<id>.jpg` 原圖、`<id>m.jpg` 遮標註版，共 324 張 |
| 來源 PDF | claude.ai 專案「病理實B複習」的專案檔案 |
| 模板、build.py、align_check.py | 考前小窩、`cla-study-site-skills` |

取回 data.json：
```python
import re, json
s = open("index.html", encoding="utf-8").read()
d = json.loads(re.search(r'<script id="site-data" type="application/json">(.*?)</script>', s, re.S).group(1))
json.dump(d, open("data.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
```

## 永遠不可改
- `site.storageKey` = `pathlab-b-final-drill-1151`、`site.dbDoc` = `pathlab-b-final-drill-1151`（2026-12-03 v2.2 起；原為 `cmu-patho-lab-b-final-v1`／`progress`，使用者同意舊進度不接）
- 題目 id：`<章前綴><兩位數>`，章前綴 `cv` 心血管、`hm` 造血、`rp` 呼吸、`ur` 腎泌尿、`gi` 胃腸肝膽、`gb` 生殖乳房。id 就是作答紀錄的 key，要加題只能往後加新 id；拿掉的題目只能不顯示，id 不可重用。
- 已拿掉不用的 id：cv19、cv20、cv22、cv23、ur21、ur27（標註遮不乾淨）、cv24（D43 的陳舊性心肌梗塞和 D44 衝突）。

## 製作時用的程式
當時的抽圖、遮標註、加題、實測程式都沒有保留（2026-11-21 刪除）：它們產生的題目與圖片已經全部在 `../index.html` 與 `../fig/` 裡，通用的做法（抽圖 `pdf_figs.py`、組裝 `build.py`、遮標註方法、實測項目）都在 `image-id-drill-site` skill。需要時照 skill 重做即可；若要舊版程式，可在本 repo 2026-11-21 的 commit 歷史找到。

遮標註的經驗值（重寫時參考）：D43 共筆與玻片總整的標註有純藍、純綠、淡綠圈、鮮紅手寫、白底黑字標籤，以及直接打在圖上的黑字黑框與灰黑中文字；藍綠紅用顏色差抓、黑字用「低飽和度＋細筆畫」抓，inpaint 後羽化貼回，黑字要逐張看過才遮，避免遮到組織。

## 圖片來源
| 來源 | 用在哪 |
|---|---|
| D44 共筆 n07/n09/n10（洩題） | cv01–05、rp01–08、ur01–05，原圖乾淨不用遮 |
| `期末玻片總整-1~4` | 各章玻片主體（z1 心血管＋造血、z2 呼吸＋泌尿、z3 生殖、z4 肝膽） |
| `44病理實期末-1/-2` | 44 屆考後回憶的原圖與三張講堂投影片（Budd-Chiari、膽固醇息肉、血色素沉著症） |
| `D41病理實期末` | 類癌、黏液瘤、靜脈曲張、肝硬化、結腸腺癌、寄生蟲闌尾炎、HCC |
| `1081牙3病理實驗期末考` | 肝細胞癌合併肝硬化 |
| D43 共筆 n08–n13 | v1.1 補的看片圖（warn／must 寫「圖片來源：D43 共筆 nXX p.X」） |
| 今年講義 L08 | 造血 hm19–hm63（DC01–DC14），造血章排最前面 |
| 今年講義 L07 | 只對照文字，沒有取圖（講義圖是課本圖，不是數位切片） |

## 出題規則
- 干擾選項只從同一節／同部位抽，不跨部位；同診斷不同圖拿到不同的干擾組合，每次 build 結果固定。
- 選項只寫英文（考卷寫法）；中文放在答完後的逐選項詳解：正解「正確：英文（中文）。…（出處）」，干擾「英文（中文）：和這張圖的差別」。
- 洩題與考古原題（`leak:true`）：題幹與四個選項完全照原文、原順序。

## 必考規則
- 以 D44 共筆為準；D43 只在老師和今年相同時才算（呼吸章 D43 n10 張裕煒老師寫「以下四片會考」→ rp11–rp22 必考）。
- 必考來源：D44 洩題、44 屆考後回憶實際考出、D44 n11 老師說重要、考古三次以上。
- 依診斷標：上面這些診斷在 D43 共筆或玻片總整裡的其他圖也標必考，標記文字只寫「圖片來源：…」。
- D43 圖有遮不掉的圈、框、字就不收。
- L08 的良性濾泡增生（hm23–25）、濾泡性淋巴瘤（hm32–34）同診斷但不是 D43，暫未標必考。

## 重建 / 更新步驟
1. 從 `../index.html` 取回 data.json（上面的程式）。
2. 新圖：今年講義用 skill 的 `pdf_figs.py --both`（像 L08 一樣，內嵌原圖沒有標註就直接當作答圖、有標註的當原圖）；共筆圖遮標註見上面的經驗值。
3. 以 data.json 為底加新題（id 往後加），新診斷補看片重點、鑑別與當干擾選項時的說明。
4. 一律從考前小窩抓最新 kit：`python3 <kit>/scripts/build.py <kit>/assets/template.html data.json theme.css out/index.html --prompt <kit>/references/prompt.md` → `align_check.py` → 照 skill 的項目用 Playwright 實測。
5. 發布時只傳 index.html 與改動的圖；發布後同步回這個 repo。

## 版本紀錄
- **v1.0（2026-11-15）**：119 題、6 章。11-19 換模板（加「只出必考」篩選、錯題本／收藏本改表格），內容沒動。
- **v1.1（2026-11-19）**：加 L08 造血 45 張、D43 共筆 45 張；下午拿掉 7 張、rp11–rp22 補必考（202 題、必考 75）；傍晚改成依診斷標必考，再補 16 張 D43 圖（218 題、必考 111）。新診斷：陳舊性心肌梗塞、卡斯特曼病、胃 MALT 淋巴瘤、漿細胞瘤、ALL、原發性血小板增多症。新增口訣 mn8、mn9。
- **v1.2（2026-11-19 晚上）**：只換模板，首頁多「下載離線版」（網站＋324 張圖打包成單一 HTML，約 65 MB；抓圖失敗會自動重試、被限流會放慢）。只改 pageTitle、version。

## 下次更新要記得
1. L09–L12 講義出來後，各章改以講義為主；D43 圖可視情況保留或拿掉（拿掉只能不顯示，id 不可重用）。
2. 講義若有新的明寫必考標記要補進去。
3. 修改既有網站時，一律重新從考前小窩抓最新 kit 再 build。
