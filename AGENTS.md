# AGENTS.md

這個 repo（`cmudstudy/cld-sites-1151`）只放 115 學年第 1 學期讀書網站的**成品與備份**，不是規則和模板的所在地。

- **不要直接改網站的 `index.html`**：每個網站都是從模板加資料組裝出來的，直接改下次重新組裝就會被蓋掉。要改網站內容，照公開技能庫與總部的規則改資料後重新組裝。
- **規則、模板、交接紀錄位置**：
  - 公開技能與模板正本：`cmudstudy/cmud-study-skills`（`skills/`）
  - 作者的私人總部與交接紀錄：`cmudstudy/ai-center-cmud-study`（讀得到的話先讀那裡的 `AGENTS.md`；讀不到就只做閱讀與建議，不要推送）
- **分支**：`draft`＝全部最新版；`main`＝已上架，GitHub Pages 只發布 main。只有作者說要上架時才動 main。
- **各網站的資料**：網站資料夾裡 `index.html` 的 `<script id="site-data">` 那一段就是該站的資料（題目、詳解、章節）；資料夾與科目的對照見 `README.md` 表格。考前小窩的資料在 `study-hub-site-1151/data.json`。
- 這個 repo 是公開的：不要放交接、待辦、帳號設定或講義等原始教材。
- **自動檢查**：推 `draft` 或 `main` 時 GitHub Actions 會跑 `.github/scripts/check_sites.py`（只檢查、不部署）。這支是總部 `tools/ci/check_sites.py` 的複本，要改先改總部。不要強制推送或刪除 `main`。
- **上架後實測**：推 `main` 後會再跑 `.github/scripts/smoke_sites.py`，等 GitHub Pages 換成新版，用真的瀏覽器打開每個網站（程式錯誤、讀不到的檔案、版面溢出、標題、雲端同步、刷題能不能作答），手機截圖在那次執行的 Artifacts。上架後看 Actions「上架後實測」是不是綠燈；也可以手動 Run workflow。
