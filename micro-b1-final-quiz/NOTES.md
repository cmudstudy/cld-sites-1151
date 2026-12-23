# 微免B1 期末刷題網 — 維護備忘

網址：https://claude.ai/artifact/T3MeuBRjqnDRZjNek5pGPd
範圍：L09–L16（以今年 1151 上課講義為準，依 `微生物免疫學B1教學大綱_1151.docx`），期末考 2027/01/05。

## 絕對不能改（改了所有人的作答紀錄會消失）
- `site.storageKey` = `micro-b1-final-quiz-1151`（2026-12-03 v2.3 起；原為 `cmu-mib1-fin`，使用者同意舊進度不接）
- `site.dbDoc` = `micro-b1-final-quiz-1151`（原為 `mib1fin`）
- 每一題的 `id`（＝`src[0]`，例如 `DF1141-20`、`N1152-63`）。新出處只能**追加**在 `src` 後面。
- 期中刷題網是另一組（`mib1mid`），兩站各自獨立，不要互相覆蓋。

## 出處代碼
- `DF`＝牙醫系期末、`CF`＝中醫乙期末，後接學年度＋學期（`DF1141`＝114 學年第 1 學期）。
- `N`＝國考牙醫學（二）（`N1152`＝115 年第二次）。
- `src` 由舊到新排列，`ys` 要與 `src` 推出的年份順序一致。

## 資料都在 index.html 裡
- 題庫、主題：`<script id="site-data">`（JSON）與 `<style id="theme">`，用程式取出就是 data.json 與 theme.css。
- 排除題與理由：`data.excluded`。
- 改答題與理由：題目的 `n` 欄位以「⚠️」開頭者（網站上顯示「依講義改答」），`as` 註明依講義或教科書。
- 任一正解即算對：`a` 有多個答案的題目。

## 修改流程
1. 從此資料夾的 `index.html` 取出 data.json、theme.css（或從已發布網址讀 `index.html`，不要讀進對話）。
2. 改 data.json，用 `exam-quiz-site` skill 的 `build.py` 以最新模板重新組裝。
3. 發布回**原網址**（不要新建），版本號遞增，並更新此資料夾的 `index.html`。

## GitHub Pages 鏡像
- 2026-12-01 起放在 `cmudstudy/cld-sites-1151` 的 `micro-b1-final-quiz/`（本資料夾就是 Pages 版本體），網址 https://cmudstudy.github.io/cld-sites-1151/micro-b1-final-quiz/ （repo 開啟 Pages 後生效）。舊的 `mayshowgunsmore.github.io/micro-b1-final-quiz/` 已撤下。
- 鏡像的 `index.html` 與 artifact 完全相同（同一份檔案）。2026-12-03 起（v2.2）網頁內含 Firebase 設定：在 Claude 裡照舊用 Claude 帳號同步；在 GitHub Pages 上，錯題本方塊裡的「雲端同步」色塊可用 Google 登入，紀錄存到 Firebase `users/{uid}/sites/micro-b1-final-quiz-1151`，沒登入就存瀏覽器 localStorage。兩邊紀錄不互通。下載功能走瀏覽器原生下載。
- 更新時：artifact 原網址 → 本資料夾 `index.html`（draft 分支）→ 上架時同步到 main。

## 題目來源（專案「微免B1複習」）
10 份校內期末卷（1092–1141）＋ 12 份國考（110-1～115-2）；逐題篩選紀錄在專案文件 `claude/期末題庫篩選索引.md` 與 `claude/期末題庫複核調整_20261115.md`。

## 兩個分支的差別
- 2026-12-23：main 的 `index.html` 內嵌提示詞用 main 小窩 `kit/` 的版本（draft 與 Claude 版用較新的），內容與模板程式相同；小窩 `kit/` 上到 main 後，下次重 build 就會一致。
