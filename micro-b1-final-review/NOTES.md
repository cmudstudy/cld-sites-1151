# 微免B1 期末複習網 — 維護備忘

網址：https://claude.ai/artifact/9bcmdp8WgPF1B5Y1f7sP9X（slug `459e70f4-e573-44cd-922e-8b8133a0a076`）
範圍：L09–L16，**內文以今年 1151 上課講義為準**；去年（D44）共筆 n09–n16 只作參考。期末考 2027/01/05。

## 只有這一個網站
2026-11-14 曾誤建第二個網站，已合併回本站並刪除。要改網站一律發布到上面的 slug，不要新建。

## 絕對不能改（改了所有人的進度與雲端同步會歸零）
- `site.storageKey` = `micro-b1-final-review-1151`（2026-12-03 v2.2 起；原為 `cmu-micro-fin`，使用者同意舊進度不接）
- `site.dbDoc` = `micro-b1-final-review-1151`（原為 `progress`）
- 節的 id 或切法有變動時，改用 `contentVersion` ＋ `secMap`（目前 `contentVersion` = `2026-11-14-merge`）。現在已經有人在用，下次換 `contentVersion` 時 `secMap` 要列出「舊 id → 新 id」，不能再用空的 `{}`。規則見 `interactive-review-site` skill 的 schema.md。

## 卡片切法（2026-12-23 v2.5 重切）
- 照講義小標切成 135 張內容卡，加每章一張總覽卡（`Lxx-0`，`overview:true`，不放測驗），共 143 張；每張 1～4 題，共 288 題（自編 47 題標「自編」）。
- 舊的 48 張代號（`L09-1`…`L16-6`）全部保留，給拆出來最接近原內容的那張；新卡從各章下一個號碼往後編，所以**代號順序不等於上課順序**，顯示順序看 data.json 的排列。
- 沒有換 `contentVersion`，也不用 `secMap`：題目留在原卡原位的 110 題（原 174 題）作答照舊，其餘 64 題要重做；卡數變多，完成百分比會下降。
- 之後要補內容用子卡（`L12-6a` 這種），不要再重切。
- `checklists/L09.csv`～`L16.csv`：今年講義逐項清單（對到哪張卡、刻意不放的原因），改內容後用 `coverage_check.py` 再跑一次。

## 必考標記的兩種來源（每則都附出處）
- 出處 `L09 p.11` → 今年講義原文，依考古題重複頻率判定，**不是老師親口說的**。
- 出處 `共筆 n09 p.4` → 去年共筆裡老師親口說的標記（師說、常考、不會考）。

## 圖
`fig/` 底下共 160 張：2026-12-23（v2.4）起 L09–L16 都取自今年講義（代號 `L09-p13-1`＝L09 第 13 頁第 1 張），只有 5 張今年講義沒有對應的圖沿用去年共筆：`n10-p22-1`、`n10-p23-2`、`n10-p28-2`、`n11-p20-1`、`n12-p25-1`（只留 MIC 試管部分）。檔名就是 data.json 的 `figSize` 代號。

## 修改流程
1. 從此資料夾的 `index.html` 取出 `<script id="site-data">`（data.json）與 `<style id="theme">`（theme.css）。
2. 改 data.json，用 `interactive-review-site` skill 的 `build.py` 以最新模板重新組裝。
3. 用 `publish_files` 發布到原 slug，版本號遞增（`pageTitle`、`version`、`sub` 一起改），並更新此資料夾。

## 待辦
- [ ] 今年（D45）共筆出來後，把內文與今年老師的口頭標記補進來，取代沿用的去年共筆標記。
- [x] 2026-12-23 v2.4：L09–L15 的圖換成今年講義的圖，並補 17 處講義有、原本沒放的圖。
- [x] 2026-12-23 v2.5：重切成細卡、加每章總覽卡，測驗增為 288 題（題庫優先），附講義清單 `checklists/`。

## 兩個分支的差別
- 2026-12-23：main 的 `index.html` 內嵌提示詞用 main 小窩 `kit/` 的版本（draft 與 Claude 版用較新的），內容與模板程式相同；小窩 `kit/` 上到 main 後，下次重 build 就會一致。
