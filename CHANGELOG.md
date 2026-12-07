# Changelog

All notable changes to this project are documented here.
Versions follow `MAJOR.MINOR.PATCH`: MINOR for tested new features, PATCH for bug fixes.

## [0.7.0.37.33] - 2026-12-07

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 「預約下次治療」改依學生資料的每週治療時段：例如設定 Tue 9:00–9:30，就預約下一個最近的星期二 9:00–9:30；服務類型固定為 Direct Therapy Time，Individual 或 Group 依學生資料的計畫決定。學生資料沒有填每週時段時不會預約，並以紅字提醒先完成學生資料。

## [0.7.0.37.32] - 2026-12-05

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- Chrome 擴充功能：掃描 ACE 遇到同名同姓的學生時先停下來問是哪一位，你檢查並選好後，用那一位重新檢查這一格，再繼續往下掃描。

## [0.7.0.37.31] - 2026-12-05

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- ACE Group Size 填同一時段有上課的人數（兩位都上課填 2，只有一位填 1）；沒上課的學生只填 Group、不填 Group Size；計畫是 Group 但病歷選 Individual 的學生，和同時段的 Group 學生算同一組。
- 病歷的模式選 Group 時，服務類型只能選 Absent Student、Direct Therapy Time、Make-Up、School Not in Session、Therapist Absent、Unavailable Student；既有的 Group 病歷若是其他類型，自動改成 Individual 的同一類型。

### 新增
- Chrome 擴充功能：ACE 清單有同名同姓的學生時標「需選人」，讓你打開檢查後選擇是哪一位，這次的填寫檔都用你選的那一位；換別週的檔案時再選一次。

## [0.7.0.37.30] - 2026-12-05

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 交接 Excel 表頭的 Frequency 下一行加上 Service type（Group 或 Individual）。
- 一個人上 group 的治療（同一天同一開始時間沒有其他學生一起上課），病歷的中英文追蹤第一行自動加上 `No appropriate student to group with.`；每次病歷或基本資訊存檔都重新檢查，有了同時段的 Group 病歷就自動拿掉。ACE 不再另外加這句，直接用英文追蹤。
- ACE 填寫檔改成一次一週，從下拉選單選週一到週日；Group 字母整週連續排（A、B、C…），下一週重新從 A 開始。
- Chrome 擴充功能：載入填寫檔後自動掃描 ACE，只有已填過但和 TheraNote 不同的格子需要你決定是否覆蓋；新增「從 [週幾] 開始填」選單。

## [0.7.0.37.29] - 2026-11-28

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 打開學生基本資訊時，最上方寫出還缺哪些欄位，沒填的欄位名稱以橘色加 ⚠ 標出；邊填邊更新，填齊後提示消失。

## [0.7.0.37.28] - 2026-11-28

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生名單標出基本資訊沒填完整的啟用中學生：名字改成橘色加 ⚠，名單下方寫出共有幾位；滑鼠移到名字上會列出缺哪些欄位，右鍵新增「編輯基本資訊…」可直接補齊，補好後標示即消失。

## [0.7.0.37.27] - 2026-11-27

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- KeepCurrent：填寫前先查那位學生的 Session Notes，同一天已有開始時間與時長都相同的 Occupational Therapy 就標「已存在」並跳過，避免重複填寫；同一天但時間或時長不同就標「需確認」，由使用者選「照樣填寫」或「跳過」。

## [0.7.0.37.26] - 2026-11-27

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- ACE 填寫檔與 Excel 交接匯出前檢查病歷：有病歷沒填完整就不匯出，改在主視窗旁列出清單，點兩下打開病歷補齊，補好的即時標成「✓ 已補齊」，全部補齊後可直接回到匯出（保留日期與學生名單）。取代原本的「照樣存檔」。

### 修正
- KeepCurrent：學生改用名字比對、不分大小寫（Dashboard 是「姓, 名」，TheraNote 多半只有名字），先前大多找不到或找錯。
- KeepCurrent：Dashboard 上有同名學生而 TheraNote 沒有姓氏（或姓氏分不出來）時，面板警告並用黃框標出那幾位，由使用者點選正確學生的表單後才填入，填好後再提醒確認。

## [0.7.0.37.25] - 2026-11-27

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- ACE 填寫檔一併存入 Pre-School 學生的病歷（格式 `theranote-ace/2`），供 KeepCurrent 使用；ACE 照舊可讀。
- Chrome 擴充功能支援 KeepCurrent（mykeepcurrent.com）：從 Dashboard 開始，自動逐位打開 Create Service History 填好 Session Date、Service Application Type、Session Type、Title、Direct Time、Start Time、Include Session Note、IEP 目標、Strategies、Description 和 Student Progress，停下來讓使用者勾 Routines、檢查後按 Save，存好自動到下一筆。

## [0.7.0.37.24] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 整天取消、預約延期、預約取消的勾選清單：勾選的列是藍底白勾、整列淡藍底色，沒勾的是空框、灰字，不用滑過去就看得出來；清單上方多了「全選」「全不選」。

## [0.7.0.37.23] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 課表：在週一到週五的標題按右鍵，可選 School Not in Session、Therapist Absent、Unavailable Student，挑未來一個月內的那一天、勾選學生（預設全選），自動替每個時段新增這個原因的病歷。
- 課表整天取消時，那天若已有這些學生的病歷，會列出來讓你勾選要延到下一週的，沒勾的被新的病歷取代。
- 日期模式：今天或之後、有病歷的日子多了「預約延期」（延 1–8 週，勾選要延的病歷）和「預約取消」（選原因，可先把預約延期，或直接取代；沒勾選的照舊）。

## [0.7.0.37.22] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- ACE 擴充功能：每處理完一格（存好、按 Cancel、跳過或保留原資料），自動在 ACE 打開下一個「待填」或「需確認」的格子。
- ACE 擴充功能：ACE 那格已有資料時，改成跳出對話框，並排顯示 ACE 現在的內容和準備填入的 TheraNote 資料，標出不同的地方，再選「取代」或「保留」。
- ACE 擴充功能：已在 ACE 打開檢查的格子按「填這一格」，直接在同一個視窗填，不關掉重開。

### 修正
- ACE 擴充功能：存檔後 ACE 重新載入週表時，等遮罩消失才找下一位學生。

## [0.7.0.37.21] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- ACE 擴充功能：在清單上點任一格，自動在 ACE 打開那一格的 Edit Therapist Time 視窗，方便檢查，不用自己在週表上找；只打開、不填資料。再點別格會先按 Cancel 關掉前一個；按「填這一格」或「掃描 ACE」也會先關掉它。

### 修正
- ACE 填寫檔：Unavailable Student 的 Minutes 一律是 0，不論病歷的時間。

## [0.7.0.37.20] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- ACE 擴充功能掃描或跳過後，下一格打不開的真正原因：ACE 的 Cancel 在視窗底部工具列，擴充功能找不到，就改用 close()，把 ACE 重複使用的那個填寫視窗整個銷毀了。現在從底部工具列找到 Cancel 按下；萬一找不到也只把視窗藏起來，不會銷毀。
- 按鈕改回直接執行按鈕的程式（0.7.0.37.19 改成模擬點擊，是錯誤的猜測）。

## [0.7.0.37.19] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- ACE 擴充功能掃描時只有第一格打得開：按 Cancel、Add、Remove 等按鈕改成像真人一樣點擊按鈕本身，不再只執行按鈕的程式，讓 ACE 完整關閉視窗後，下一格才打得開。
- 找 Edit Therapist Time 視窗時，查看所有開著的視窗，不只最上層那一個。
- 掃描遇到錯誤時停下，並顯示停在哪一格、原因是什麼；不再略過錯誤、繼續點下一格。

## [0.7.0.37.18] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- ACE 擴充功能：Chrome 重開後、還沒點過工具列按鈕就打開 ACE 時，面板讀不到進度（Access to storage is not allowed）。現在背景程式在瀏覽器啟動時就開放，面板讀不到時也會自己請求一次。
- ACE 擴充功能：重新載入擴充功能後，還開著的 ACE 頁面不再丟出「Extension context invalidated」錯誤，改成在面板提示重新整理頁面。

## [0.7.0.37.17] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- ACE 擴充功能選好填寫檔後不再自動掃描、也不會自動打開學生的視窗，而是待機；按「掃描 ACE」才比對 ACE 已有的資料，或直接選一格按「填這一格」。原本的「重新掃描」按鈕改名「掃描 ACE」。
- ACE 填寫檔存檔成功後，視窗自動關閉；寫入失敗時視窗保留，可以改資料夾再試。

## [0.7.0.37.16] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- ACE 填寫檔：Annual IEP Report、Evaluation、Re-Evaluation、Screen、Student Observation、No-Show 不再加 Documentation。Direct Therapy Time、Make-Up、Absent Student、Unavailable Student、School Not in Session、Therapist Absent 照舊加。

## [0.7.0.37.15] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- ACE 擴充功能選好填寫檔後先掃描 ACE：已經有資料的格子打開讀取、和填寫檔比對後按 Cancel 關閉，不改任何資料。一致的標成「已完成」，不一致的標成「需確認」並列出哪裡不同（例如 Minutes：ACE「25」、檔案「30」），空的格子照原本待填。面板新增「重新掃描」按鈕。

## [0.7.0.37.14] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 今天以前的病歷還有沒填的部分（依服務類型需要的時間、目標表現、活動、記錄、追蹤）時，學生卡片、日期清單、地點清單以紅框標示並寫出缺什麼；再打開這份病歷時，上方紅字提醒、缺的欄位標題變紅，填好就消失。剛新增或預約的病歷第一次開啟時不提醒。
- ACE 填寫檔存檔前，列出還不能填進 ACE 的每一份病歷（日期、時間、學生、缺什麼），可直接打開去修改或照樣存檔；存檔成功或失敗都跳出提醒。
- ACE 擴充功能的面板可以拖曳標題列移動，位置會記住。

### 修正
- ACE 擴充功能按「跳過」後，確實按 Cancel 關掉 ACE 視窗，並等週表重新載入才找下一位學生，不再出現找不到清單的錯誤。

## [0.7.0.37.13] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- ACE 擴充功能：那一格已經有資料時，面板改問「取代」或「跳過」。取代會先刪掉 ACE 視窗裡原有的資料再填入，按 Save Changes 才生效；跳過會關掉 ACE 視窗，不改任何資料，這格標記為跳過。原本只能選擇加在後面或停下。

## [0.7.0.37.12] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- ACE 填寫檔：Group 病歷同一時段只有一位學生有上課時，那份治療的 Comments on Log 也先加一行 `No appropriate student to group with.`，並且不加 MA ACCESS Billing；Group Size 只算有上課的學生。
- ACE 填寫檔：當天計畫是 Group 的學生，Unavailable Student、Absent Student、School Not in Session、Therapist Absent 即使病歷是 Individual，也填在 Group Time，和同一時間的組同一個 Group。

## [0.7.0.37.11] - 2026-11-21

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- ACE 擴充功能找不到學生：TheraNote 沒有填姓、整個名字寫在名字欄的學生（例如「Cole Crudup」），在 ACE 清單裡對不到。現在改用完整姓名比對；沒有姓的學生，在 ACE 清單裡只有一位同名時，也用名字找。ACE 清單分頁、學生不在這一頁時，會提示翻頁。

## [0.7.0.37.10] - 2026-11-20

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 全螢幕時按 Compare 或 Book next session，視窗會跳出全螢幕。原因是對照病歷的分頁在放進畫面前就先顯示，短暫成為一個獨立視窗。

## [0.7.0.37.9] - 2026-11-20

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 診斷記錄：`~/Library/Logs/TheraNote/theranote.log` 記下程式結束的原因（未處理的錯誤、當機、Qt 警告、哪段程式關了視窗或結束程式），只有程式位置和錯誤訊息，不含病歷內容，也不會傳出這台電腦。用來找全螢幕時按 Compare 或 Book next session 會黑屏關閉的原因。

## [0.7.0.37.8] - 2026-11-20

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 「預約下次治療」只出現在學生最新的一份病歷上。在舊病歷上按這個按鈕，而下一次已經有病歷時，程式會黑屏關閉。

## [0.7.0.37.7] - 2026-11-14

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 基本資料的計畫欄位改名 Service plan，一列一項：Plan type（IEP／504 單選，預設 IEP）、Date（從日曆選）、Service type（Individual／Group，預設 Individual）、Frequency。
- Pre-School 學生的 Frequency 改成次數、天數、單位三個下拉（也可直接打字），交接表頭寫成 `1 times per 7 days, 2 units`；改 Grade 時立刻切換。舊計畫只填過其中一種時，照它填的印。
- 課表：計畫是 Group 的學生，同一時段有兩位以上時合併成一張「Group · N 人」卡片。
- ACE 填寫：計畫是 Group 的學生做了 Individual 治療時，填在 Group Time、自成一組，Comments on Log 先寫 `No appropriate student to group with.` 再接追蹤，不加 MA ACCESS Billing。

### 變更
- 有計畫沒填日期時的提示改成「日期格式錯誤：至少有一份計畫沒有填寫日期，請填寫日期」。

## [0.7.0.37.6] - 2026-11-11

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 基本資料的 Grade 改成下拉選單（Pre-School、K、1–12）。舊資料依內容自動對應，例如 `Pre-K` → Pre-School、`Kindergarten` → K、`3rd` → 3；認不出的保留原文。
- Grade 是 Pre-School 的學生，Individual 多一個服務類型 No-Show；ACE 填寫時放在 Direct Time，分鐘數是結束減開始，另加 Documentation 5 分。

### 變更
- ACE 填寫：Collaboration、Home Program、IEP Meeting/Meeting、Progress Report、Scheduling 不再加 Documentation 5 分。同一位學生同一天有兩份病歷時，其他類型仍各加一份 Documentation。

## [0.7.0.37.5] - 2026-11-11

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- ACE 擴充功能改用 TheraNote 的圖示，版本號與 TheraNote 相同。
- ACE 頁面上的面板平常不顯示，點 Chrome 工具列的 TheraNote 圖示才打開，再點一次或按 ✕ 關閉。

## [0.7.0.37.4] - 2026-11-11

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- ACE 填寫檔的存放資料夾可以自己選，選一次就會記住；沒選過時存到「下載」。同名檔案已存在時會先問要不要取代。

## [0.7.0.37.3] - 2026-11-11

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 側邊欄「ACE 填寫檔」：把一週的病歷存成 ACE Portal 填寫檔，每位學生每天一格，列出要填的 Direct／Group／Indirect 內容；Consult、缺英文或缺時間的格子標為要手動填。
- Chrome 擴充功能（`chrome-extension/`）：在 ACE 週表逐格打開 Edit Therapist Time 並填好，停下來讓你檢查、自己按 Save Changes 後才換下一格。

## [0.7.0.37.2] - 2026-11-11

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生模式的病歷卡片與日曆模式的病歷清單，會顯示每份病歷的模式＋服務類型（例如 `Group - Make-Up`）。

## [0.7.0.37.1] - 2026-11-11

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 病歷在時間下方選模式（Individual／Group）和 ACE 的服務類型；Group 只列出兩種模式共有的 12 項。下方欄位依類型顯示：Direct Therapy Time、Make-Up 是完整版本，Evaluation 這一類和 Collaboration 只有中英文記錄，其他類型不顯示。
- 中英文病歷各分成「記錄」與「追蹤」兩格，記錄框右鍵可「移到追蹤」。
- 新增 Underlying deficit 下拉（Visual Motor Coordination、Sensory Processing），只在 Direct Therapy Time、Make-Up 時顯示。
- 匯出翻譯時記錄與追蹤之間加一行 `--- FOLLOW-UP ---`，貼回時依它拆回兩格；Excel 交接表的 Comment 欄仍是一格，追蹤以 `* **Follow-up:**` 接在記錄後面。

### 變更
- 舊病歷自動轉換：individual、group 變成該模式的 Direct Therapy Time，consult、collaboration、make up 變成 Individual 的同名類型；舊病歷的 Underlying deficit 視為 Visual Motor Coordination。
- 第一次開啟時列出記錄裡找到 follow-up 的舊病歷，勾選後才搬到追蹤；之後可從 TheraNote 選單「重新檢查 Follow-up…」再做一次。
- Excel 交接表的 Session Type 欄改填「模式＋服務類型」，例如 `Individual - Direct Therapy Time`。
- 沒有記錄也沒有追蹤的病歷不再匯出給翻譯。

## [0.7.0.37.0] - 2026-11-07

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 中文句子裡英文名字後面接著小寫英文時（例如「Anna copy letter 後，完成了…」），只把名字換成代號，後面的英文動作保留原文，不再整段被當成人名。

## [0.7.0.36.0] - 2026-11-07

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 學生姓名分成「名」（必填）和「姓」（選填，用來區分同名的學生）。匯出翻譯時以名為主換代號：病歷只寫名字的地方，貼回後不會再被換成全名；寫了全名的地方仍還原成全名。同名的兩位學生在貼回預覽中以全名區分。舊學生的姓名會整個留在「名」欄，按 ✎ 把姓移到「姓」欄後才會套用新的方式。

## [0.7.0.35.0] - 2026-11-02

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- Excel 匯出新增「Progress Report」模式：選一個日期，依基本資訊的地點每個地點一個分頁，列出所有啟用中學生當天計畫的每個 goal；名字合併成一格，Progress 欄先填入 goal 原文方便編輯。原本的匯出改稱「交接模式」，行為不變。
- 學生頁的病歷卡片標出當次每個目標的表現（met、not met、not addressed、--），以顏色區分，滑鼠停留可看目標全文。

## [0.7.0.34.0] - 2026-11-01

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生基本資訊新增「MA billing」勾選項，勾選後會顯示在病歷上方的基本資訊中。舊學生預設不勾選。

## [0.7.0.33.0] - 2026-11-01

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 下拉選單和日期欄只能點擊修改：滑鼠滾輪滑過時改為捲動頁面，不會誤改目標表現、時間、地點或日期。打開的選單清單仍可用滾輪捲動。

## [0.7.0.32.0] - 2026-10-31

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 同一位學生同一天可以新增多份病歷（例如上午、下午不同的治療），不再提示「已經有一份病歷」；病歷日期也能改到已有病歷的那天。同一天的病歷依開始時間排列。
- 病歷上方新增「預約下次治療」按鈕：新增七天後同一時段、同一位學生的病歷（沿用 Session type），開啟後和原本那份左右對照。重複按不會多出第二份。

### 變更
- 目標表現改成下拉選單，從 met、not met、not addressed 中選一個；`--` 表示沒有記錄。以前手動輸入的分數（如 75%）保留並照常匯出。
- 所有下拉選單都加上向下箭頭，一看就知道可以點開。
- 「對照其他病歷」的清單會顯示開始時間，同一天較早的那次排在最前面。

## [0.7.0.31.0] - 2026-10-29

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 每份 IEP/504 計畫多了 Frequency（每月治療分鐘數），從 30、60、90… mins/month 中選，和該計畫的日期、目標綁在一起；新計畫預設沿用目前計畫的 Frequency。
- Excel 匯出表頭的 `Frequency:` 會填入該頁籤計畫的 Frequency，例如 `Frequency: 60 mins/month`；沒選就留白。病歷上方的基本資訊也會顯示。

### 變更
- 基本資訊對話框多出的空間改放在最下方，不再把 Goals 和 School year 隔開。

## [0.7.0.30.0] - 2026-10-28

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- IEP/504 計畫可以保留歷史：快到期時在基本資訊按「＋ 新的計畫」，填入新的 IEP/504 日期和新的目標；舊的日期與目標都保留，可從下拉選單切換顯示、修改，或刪除填錯的計畫。
- 每份病歷依它的日期使用當時有效的計畫：新計畫日期當天起用新的目標，之前的病歷維持舊目標；病歷上方的基本資訊與對照病歷也顯示各自那時的計畫。

### 變更
- Excel 匯出：選的期間內跨了新的 IEP/504 日期或新學年時，同一位學生的檔案會分成多個頁籤，格式相同，各頁籤用當時的計畫日期、目標與學年。頁籤名稱為 `學年_IEP/504 日期`，例如 `2026-2027_IEP 10∕29∕26`、`2027-2028_504 10∕29∕27`。
- 基本資訊對話框的 Goals 移到 IEP/504 Date 正下方，跟著所選的計畫切換。

## [0.7.0.29.0] - 2026-10-28

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生基本資訊多了 IEP/504 Date：預設是 IEP，匯出時表頭顯示 `IEP Date`；勾選「504 計畫」後改顯示 `504 Date`，後面接所填的日期。
- Goals 改成一個目標一列，可自行新增、移除（Goal 1、Goal 2…自動重新編號），每位學生的目標數量不限。
- 每份病歷可勾選 Session type（Group、Individual、Consult、Collaboration、Make up，一次一個，預設 Individual）。
- 每份病歷可為每個目標填入當次表現：例如 75%（只填數字會自動加上 %）、或 not met；沒填就是沒有記錄。對照其他病歷時也會顯示。

### 變更
- Excel 匯出改用新的學校表單：每次病歷一列，依序是 Date、Time（如 9:30-10:00）、Session Type、Activity、Comment，以及每個目標一欄分數；目標欄數依學生的目標數量增減，沒有記錄的分數顯示 `--`。表頭第二列逐行列出 Goal 1、Goal 2…。
- 舊資料：原本寫在同一格的 Goals，會依「1. 2. 3.」這類編號自動拆成 Goal 1、Goal 2、Goal 3（沒有編號就當成一個目標）；以前的病歷都視為 Individual。

## [0.7.0.28.0] - 2026-10-28

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 日期模式在學生上按右鍵，多了「複製英文病歷」，直接把那份英文病歷放到剪貼簿；還沒有英文病歷時這個選項是灰的。

### 變更
- 右鍵選單裡「刪除病歷…」移到最後，與複製選項之間有分隔線，避免誤點。
- 刪除病歷的警告視窗改成明確的「刪除」與「取消」按鈕，預設是「取消」（按 Return 或 Esc 都不會刪除），只有按下「刪除」才會刪掉。

## [0.7.0.27.0] - 2026-10-27

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 課表重新設計：整張課表放在圓角卡片上，每個時段是一條圓角橫列（隔行深淺不同、列與列之間留白），星期之間以淡線分隔，今天的星期以藍色圓角標籤標示。
- 每位學生有固定的顏色，同一個孩子在一週各天的卡片顏色相同，名字粗體、時段與領取教室以灰色小字列在下面；淺色與深色模式都適用。

## [0.7.0.26.0] - 2026-10-27

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 地點模式的學生清單改成卡片：名字放大加粗，下面列出 Diagnosis、Age、Grade、Classroom（沒填的顯示「—」），有看診時段的再多一行時段與領取教室。
- 停用的學生在地點模式也排在最後、以灰色顯示並標示「（停用）」。

## [0.7.0.25.0] - 2026-10-27

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 課表改成有格線的表格：每個星期 × 時段都有框線（沒有學生的格子也有），時段列隔行加底色，左邊的時間欄加底色並放大字體，一眼就看得出每位學生落在哪一天的哪個時段。

## [0.7.0.24.0] - 2026-10-27

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 病歷頁整頁可以上下捲動：基本資訊（例如 Goals）很長時，下方的活動與病歷不再被擠壓，往下捲就看得到。
- 「活動」欄會隨字數自動調整高度（至少 3 行），所有內容都直接顯示，不必在小框裡捲動；視窗變窄、文字換行變多時也會跟著長高。
- 對照其他病歷時，兩邊的活動欄取較高的一邊，維持左右對齊。

## [0.7.0.23.1] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 「學生教室」改名為「領取教室」，意思是去哪裡找這個孩子。基本資訊顯示為「（領取教室：301）」，課表卡片顯示「領取教室：301」；English 介面為「Pickup room」。已填的資料不受影響。

## [0.7.0.23.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 每個看診時段可以填「學生教室」：要到哪個教室接學生。下拉選單會列出其他時段用過的教室，也可以直接輸入新的；不填則留空。
- 學生教室會顯示在病歷上方的基本資訊（例如「週五 10:00 AM–10:30 AM（教室：301）」）與課表的每位學生卡片上。

### 修正
- English 介面的四個模式改為一致的名稱：Students／Calendar／Locations／Timetable（原本單複數混用，且「Students」也誤用在新增病歷、Excel 匯出的單一學生欄位上，現在這些欄位是「Student」）。
- 側邊欄的模式切換縮小左右留白，English 名稱不再被截斷。

## [0.7.0.22.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生分「啟用」與「停用」：所有學生預設為啟用；計畫完成後，在學生名單的名字上按右鍵選「停用學生」，之後也可以「啟用學生」改回來。停用的學生排在名單最後、以灰字標示「（停用）」，病歷都保留，仍可查看與新增。
- 新的「課表」模式（學生／日期／地點／課表）：依啟用學生基本資訊裡的看診時段，排出每週哪一天、哪個時段有哪些學生；直欄是星期一到五（週末有排課才出現），橫列是開始時間，同一時段的學生並列。
- 在課表點學生名字，會顯示這位學生的所有病歷；點其中一份即可開啟，也能用「對照其他病歷」同時看兩份。按「‹ 課表」回到課表。
- 在課表模式中修改學生的看診時段（學生頁的「基本資訊」，或病歷上方的「編輯基本資訊」），課表會立即更新；停用、啟用、改名也會同步。
- 課表模式的側邊欄列出「尚未設定看診時段」的啟用學生，點名字可直接看他的病歷、補設定時段。

## [0.7.0.21.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生基本資訊新增「看診時段」：每個時段是星期幾加上開始與結束時間（例如週五 10:00 AM–10:30 AM），不限一個，按「＋ 新增時段」增加、按 ✕ 移除。結束時間預設為開始後 30 分鐘，可自行修改；時間格式不對時會提示，不會關閉視窗。
- 病歷上方的基本資訊會列出所有看診時段。
- 新增病歷的預設時段改為：先看基本資訊裡同一個星期幾的看診時段（同一天有好幾個時取最早的）；沒有設定時才沿用最近一次同星期幾的病歷，再沒有就用最近一次的開始時間。

## [0.7.0.20.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 日期模式（以及地點模式的病歷清單）的時段更醒目：每一列最左邊是獨立的時間欄，開始時間以粗體強調色顯示、結束時間在下方，再以一條強調色直線和姓名分開；所有列的姓名對齊在同一個位置。沒有填時間的病歷顯示灰色「未填時間」。

## [0.7.0.19.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 「模型管理」視窗也跟著介面語言切換中英文（標題、說明、下載／刪除按鈕、狀態與錯誤訊息）。原 DataFuzzy 介面的模型管理維持中文。

## [0.7.0.18.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 「設定」：側邊欄左下角的「設定」按鈕，或 macOS 選單 TheraNote → 設定…（⌘,）。可切換介面語言（中文／English），按確定後視窗立即換成新語言，未存的編輯會先存好；下次開啟沿用這個語言，解鎖畫面也會跟著換。
- 病歷預覽跟著介面語言：中文介面優先顯示中文病歷，English 介面優先顯示英文病歷；該語言沒有內容時顯示另一種。開啟病歷與對照病歷時，也先停在該語言的分頁。
- English 介面的日期顯示 Mon、Tue… 等星期縮寫。

### 已知限制
- 「模型管理」視窗與 DataFuzzy 共用，目前仍只有中文（0.7.0.19.0 已改為跟著切換）。
- Excel 匯出的檔名格式不變（`姓名-開始日期至結束日期.xlsx`）。

## [0.7.0.17.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 改版前建立、有開始時間但沒有結束時間的病歷，開啟 App 時會自動補上開始後 30 分鐘的結束時間（最晚到 23:59）。沒有開始時間的病歷維持空白，已經有結束時間的不會被改。
- 補填時只讀寫開始與結束時間這兩個欄位，不需要密碼，也不會解密任何病歷內容或學生資料。
- 每個資料庫只補一次；之後手動清空的結束時間不會再被自動填回。

## [0.7.0.16.1] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 「對照其他病歷」時，學生基本資訊改為橫跨整個畫面、固定在最上方，不再只出現在左邊那份病歷上。
- 右邊對照的病歷改成跟左邊一樣的排法：日期與地點、開始與結束時間、活動、中英文病歷逐列對齊，方便左右比對。

## [0.7.0.16.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 新增病歷的預設時段改為參考同一個星期幾：沿用這位學生最近一次同星期幾、有填時間的病歷的開始與結束時間（例如週五的病歷帶入上次週五的時段）。每週兩天不同時段的學生，兩天會各自帶入正確的時段。
- 該次沒有結束時間時，結束時間為開始後 30 分鐘；沒有任何同星期幾的紀錄時，照舊用最近一次的開始時間，結束為 30 分鐘後。

## [0.7.0.15.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 地點改為學生基本資訊的一部分，每位學生一個地點。病歷編輯畫面不再有地點欄；新增病歷時自動帶入學生的地點。還沒在基本資訊填地點的學生，沿用最近一次病歷的地點。
- 開啟病歷時，最上方顯示學生的基本資訊（姓名、地點、Diagnosis、Age、Grade、Classroom、Case manager、School year、Goals），右上角可「編輯基本資訊」；下方才是這次的日期、時間、活動與中英文病歷，日期旁標示這份病歷記錄的地點。
- 修改學生的地點只影響之後新增的病歷，舊病歷保留原本的地點（地點模式與 Excel 匯出也照舊）。
- 新增病歷視窗選地點後，只列出地點是這裡的學生；地點模式也會列出地點已設在這裡、但還沒有病歷的學生。

## [0.7.0.14.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- 地點模式點學生後，改為顯示這位學生的全部病歷（所有地點，最新在前），不再只限所選地點。每一列以日期為標題，標籤顯示該次的地點。

## [0.7.0.13.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 病歷編輯畫面右上角新增「對照其他病歷」。清單從目前這份往前排，最接近的上一次在最上面，越往下越舊；比目前還新的病歷排在最後。
- 選好後，那份病歷會以唯讀方式並排顯示在右邊（日期、時間、地點、活動、中英文），中間可拖曳調整寬度，按 ✕ 關閉。各種模式開啟的病歷都能使用。

## [0.7.0.12.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 病歷新增「結束時間」，在編輯器的開始時間旁邊。新病歷的結束時間預設為開始時間後 30 分鐘。
- 修改開始時間時，結束時間會跟著維持 30 分鐘後；一旦手動改過結束時間，就不再自動跟著變。
- 卡片、日期清單與地點清單的時間顯示為「9:30 AM–10:00 AM」；舊病歷沒有結束時間時只顯示開始時間。結束時間與開始時間一樣不參與匯出。

## [0.7.0.11.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 變更
- Excel 匯出改成一位學生一個檔案，檔名為「姓名-開始日期至結束日期.xlsx」（例如 `王小明-2026-10-01至2026-10-31.xlsx`），取代原本「地點-匯出當天日期.xlsx」。
- 匯出視窗新增「地點」與「學生」下拉選單：先選地點，再從在該地點看過的學生中選人加入匯出名單；也可「加入此地點全部」，或選取名單後「移除」。每份檔案只含所選地點、期間內的病歷。
- 同一位學生在兩個地點都被加入時，檔名前面會加上地點以免重名。
- 匯出資料夾改為全部共用一個並記住；原本各地點分開設定的資料夾不再使用，第一次匯出需重新選擇。

## [0.7.0.10.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生頁姓名旁新增「基本資訊」，可填寫 Diagnosis（如 ADHD, ODD）、Age、Grade、Classroom、Case manager、School year（起訖月份與年份，例如 09/2026-06/2027）與 Goals。
- Excel 匯出時，這些資訊會自動填入表單第一列與 Goals 列；沒填 School year 時使用當前學年。表頭標籤改為正確拼字（Diagnosis、School year）。
- 基本資訊與姓名一樣加密儲存；舊的病歷本開啟時會自動加上這個欄位。

## [0.7.0.9.1] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 學生病歷卡片在滑鼠移過時的展開動畫變順。卡片陰影改為預先繪製並快取，換卡時所有卡片共用一段動畫；30 張卡片時每格重繪時間從約 52 ms 降到約 8 ms。

## [0.7.0.9.0] - 2026-10-26

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生名單上按右鍵可「刪除學生…」。刪除前會跳出警告，列出這位學生有幾份病歷，確認後連同所有病歷一併刪除，無法復原。
- 若正在編輯該學生的病歷，刪除時會先關閉編輯器。

## [0.7.0.8.0] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 日期模式的當天病歷清單，右上角可切換「依時間」或「依名字」排序。預設依時間，沒填時間的排最後，同時間再依名字排。

## [0.7.0.7.0] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 地點模式改成先列出在該地點看過的學生名字；點學生後，才顯示他在這個地點的病歷與份數，左上角「‹ 學生」可返回。
- 開始時間改用 AM／PM 顯示（編輯器、卡片、日期與地點清單）。輸入可寫 `9:30 AM`、`2:05pm`，也接受 `14:05` 這種 24 小時制。
- 資料庫仍以 24 小時制 `HH:MM` 儲存，既有病歷的時間不受影響。

## [0.7.0.6.0] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 日期模式與地點模式的「新增病歷」小視窗，改成先選地點，再從在該地點看過的學生中選人，最後確認日期；也可以選「（所有學生）」列出全部學生。
- 日期模式預設為月曆上選的日期，地點則預設為當天已有病歷的地點；地點模式預設為側欄目前選的地點。
- 新病歷的地點使用小視窗選的地點。

## [0.7.0.5.4] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 新增病歷時，開始時間也比照地點，預設為該學生上一次病歷的時間（第一份病歷維持空白）。

## [0.7.0.5.3] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 拿掉地點欄「點兩下展開清單」的操作。
- 地點欄右側改用地標圖示，提示點那裡可以從用過的地點選取。

## [0.7.0.5.2] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 病歷的地點欄：點一下可直接輸入，點兩下會展開用過的地點清單供選取。

## [0.7.0.5.1] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 病歷的「開始時間」欄右側加上時鐘圖示，提示點那裡可以選時間。

## [0.7.0.5.0] - 2026-10-25

TheraNote 分支功能測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 病歷新增「開始時間」（HH:MM，可從清單選或自行輸入，可留空），顯示在學生卡片與日期、
  地點清單中；資料庫新增 `start_time` 欄，舊資料庫開啟時自動補上。不參與匯出、貼回與 Excel 匯出。
- 側欄新增第三種瀏覽方式「地點」：列出用過的地點（含「未填地點」），選取後依日期由新到舊
  列出該地點的所有病歷，可點開編輯或右鍵刪除。

## [0.7.0.4.0] - 2026-10-25

TheraNote 分支功能測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 病歷編輯器中點兩下「中文」或「English」分頁，即複製整份中文或英文病歷。

### 變更
- 日期頁的病歷清單：學生姓名粗體、地點改成彩色小標籤、病歷開頭灰色，三者一眼分得出來。

## [0.7.0.3.1] - 2026-10-25

TheraNote 分支測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 修正
- 日期欄右側加上日曆圖示，提示點那裡可以開啟日曆。

## [0.7.0.3.0] - 2026-10-25

TheraNote 分支功能測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 學生頁姓名旁的 ✎ 可修改學生姓名；病歷編輯器日期旁的 ✎ 可修改病歷日期
  （該學生當天已有病歷時拒絕並提示），月曆標記一併更新。

### 變更
- Excel 匯出：所有地點都成功匯出後自動關閉視窗；有略過或失敗時保留視窗顯示原因。

### 修正
- 淺色主題下月曆底色是黑的、日期看不清楚，改用主題底色與文字色。

## [0.7.0.2.0] - 2026-10-25

TheraNote 分支功能測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 「Excel 匯出」：依學校表單範本，每個地點產生 `地點-匯出日期.xlsx`，每位學生一個分頁，
  依日期填入 Date／Activity（病歷的活動）／Comment（英文病歷）；超過範本 10 格會自動延伸。
  每個地點各自設定匯出資料夾並加密記住；同名檔案存在時先詢問是否取代；未填地點的病歷不匯出。

## [0.7.0.1.0] - 2026-10-25

TheraNote 分支功能測試版，尚待實機驗收。本次不建立 tag、不發佈。

### 新增
- 病歷卡片與日期清單可按右鍵「刪除病歷…」，確認後刪除，月曆標記一併更新。
  已刪除病歷若出現在之後貼回的文字中，會列為「這筆病歷已刪除」而不寫入。
- 病歷新增「活動」欄，固定在編輯器分頁上方，記錄當天的治療活動與手段；加密保存、
  自動儲存，不參與匯出與貼回。舊資料庫開啟時自動加上此欄。
- TheraNote 專屬圖示：青綠底的病歷紙加愛心。原 DataFuzzy 圖示不變。

## [0.7.0.0.2] - 2026-10-24

TheraNote 分支修正版。本次不建立 tag、不發佈。

### 修正
- macOS 建置失敗：`pyobjc-framework-Security` 的套件未附授權全文，授權檢查因此中止；
  改附 PyObjC 的 MIT 授權全文。已在 Apple Silicon Mac 建出 DMG，安裝後 `--self-test` 通過。

## [0.7.0.0.1] - 2026-10-24

TheraNote 首個分支測試版，尚待實機驗收。本分支採五段版號：前三碼 `0.7.0` 是分支的
基底版本，第四碼是功能驗收版（類似 MINOR），第五碼是測試／修正版（類似 PATCH）。
本次不建立 tag、不發佈。

### 新增
- 以學生或日期瀏覽職能治療病歷，中英文分別編輯、自動儲存；地點可沿用上次或從歷史選取。
- 病歷與匯出代號表加密保存；macOS 以 Touch ID／登入密碼驗證後讀取 Keychain，
  Linux 使用 Secret Service，沒有鑰匙圈的新資料庫可設定密碼。
- 依日期區間匯出病歷並遮蔽姓名；貼回帶標頭的修訂文字後還原姓名，確認後更新英文版。
  代號表持久保存，重開仍可貼回。
- TheraNote 的側邊欄、文件卡片、滑鼠預覽與系統淺深色介面；保留原有模型管理。
- `uv run theranote`、`uv run datafuzzy` 與 `uv run python -m datafuzzy.ot` 開啟 TheraNote；
  原 DataFuzzy 介面仍可用 `uv run python -m datafuzzy` 開啟。
- 建置腳本改產出 TheraNote DMG／AppImage，隨附系統鑰匙圈依賴及第三方授權。

### 待實機驗收
- macOS Touch ID／密碼解鎖、未公證 App 的鑰匙圈提示、外觀與浮起動畫、DMG 啟動，
  以及真實模型下的姓名遮蔽品質。

## [0.7.0] - 2026-10-07

Verified by hand on an Apple Silicon Mac. English names written inside Chinese text are
found; everything below was released as the test builds 0.6.1–0.6.2.

### Added
- New optional model in the model manager, **中英夾雜人名** (XLM-RoBERTa large, about
  578 MB): it reads the context, so English names in Chinese text are found with or
  without spaces, in lowercase, romanized or uncommon (`跟Jason說`, `跟jason說`,
  `Wei-Ting說好`), while `June跟May的報告` stays readable.
- Without a model, common English given names in Chinese text are coded from a list
  (US Social Security baby names, public domain, plus names common in Taiwan such as
  `Kiki`, `Momo`, `Sammi`), as are names after a title (`Dr. Wang說`) and before a
  possessive (`Jason's 電腦`). English-only text is unaffected.

### Fixed
- English words in Chinese text (`stand-up`) are no longer taken for Chinese names.

## [0.6.2] - 2026-10-06

Second test build of English names in Chinese text, for hands-on checks before 0.7.0.

### Added
- New model in the model manager: **中英夾雜人名** (XLM-RoBERTa large, about 578 MB). It
  reads the context, so English names in Chinese text are found even when they are
  lowercase, romanized or not common English names (`跟jason說`, `Wei-Ting說好`,
  `Hsiao-Wen有來嗎`), while `June跟May的報告` stays readable. Optional: install it if
  you work with Chinese text that has English names in it.
- English names common in Taiwan (`Kiki`, `Momo`, `Coco`, `Sammi`, `Queenie`…) are in
  the name list used without a model.
- A name after a title is found in Chinese text (`Dr. Wang說` → `Dr. [PERSON_A]說`).

### Fixed
- With the language set to 中文, English names in the text were not coded without a model
  (`Jason說好`).
- A name with a possessive (`Jason's 電腦`) was missed.

## [0.6.1] - 2026-10-05

Test build of English names in Chinese text, for hands-on checks before 0.7.0.

### Added
- English names written inside Chinese text are found, with or without spaces around
  them (`跟Jason說`, `這是Annie的電腦`, `PM是Emily Chen`). Common English given names
  (from US Social Security baby-name data, public domain) are coded in Chinese text even
  without a model; English-only text is unaffected.

### Fixed
- English words in Chinese text (`stand-up`) are no longer taken for Chinese names.

## [0.6.0] - 2026-09-19

Verified by hand on an Apple Silicon Mac. Since 0.5.1, personal data is found by a model
made for it, only personal data is coded, and everything below was released as the test
builds 0.5.2–0.5.8.

### Added
- Scope "只處理人名": only people are coded; everything else stays readable.
- Dates (including dates of birth), record, policy, account and passport numbers.
- Addresses are found by rule in Taiwan and the US, so house numbers never leak, and US
  Social Security numbers are coded.
- Installers for macOS (Apple Silicon `.dmg`) and Linux (x86_64 `AppImage`), built,
  smoke-tested with the real models and published by GitHub Actions on a `vX.Y.Z` tag.
- Help → About DataFuzzy with the licenses of every bundled package, an app icon, and
  `datafuzzy --version` / `--self-test`.

### Changed
- Personal data is found by [`openai/privacy-filter`](https://huggingface.co/openai/privacy-filter)
  instead of the English NER model; the CKIP Chinese model now finds names only.
  Companies, hospitals, places, diseases and departments stay readable.
- Long text is cut into 1024-token pieces, which keeps memory flat (~1.4 GB) however
  long the document is.

### Fixed
- Form-like text, chat logs and headings: line-by-line detection, form labels are not
  speakers, departments and disease names are not coded, an organization and its
  department share one code.

## [0.5.8] - 2026-09-19

### Fixed
- Long documents use far less memory: the personal-data model now gets pieces of at most
  1024 tokens (cut at line breaks) instead of 4096. The model computes attention over a
  whole piece, so memory grew with its length squared. On a 17,000-character text the
  peak went from 4.6 GB to 1.3 GB and detection got ~40% faster, with identical results.
  Text of any length is still processed in full.
- Memory tests on Linux measured the test runner instead of the model: a child process
  inherits its parent's peak memory (`ru_maxrss`) there. They now read the child's own
  peak (`VmHWM`), and a long-document memory test was added.

## [0.5.7] - 2026-09-19

Test build of the new personal-data model, for hands-on checks on macOS and Linux
before 0.6.0.

### Added
- Scope "只處理人名": only people are coded; emails, phones, addresses, dates, IDs,
  companies and places stay readable. On a 13-document test set: 171/174 names coded,
  nothing else touched (270/270 kept).
- Dates are coded (`[DATE_A]`), including dates of birth, and so are record, policy,
  account and passport numbers that follow no fixed format.

### Changed
- Personal data is found by [`openai/privacy-filter`](https://huggingface.co/openai/privacy-filter)
  (Apache-2.0, q4 ONNX, ~945 MB; ~0.5 GB RAM with both models, up to ~1.7 GB on long text), a model made for personal
  data instead of a news-trained NER. It replaces the English model `dslim/bert-base-NER`;
  the CKIP Chinese model now finds Chinese names only. Download it again from
  模型 → 模型管理.
- Only personal data is coded: companies, hospitals, places, diseases, drugs and
  departments stay readable. Public figures in English text in a public context
  (`Apple hired Steve Jobs`) are not coded; a private person with the same name is.
- On a test set written for this change (13 documents), compared with 0.5.6: IDs 8/20 →
  18/20, dates of birth 0/9 → 8/9, false positives 15 → 1, names 172 → 171 of 174.

### Removed
- The word lists and special cases added to work around the old models: generic
  department words, disease eponyms, code widening, lone-surname extension, the extra
  clause-by-clause pass and organization trimming.

## [0.5.6] - 2026-09-19

### Fixed
- Departments, section headings and common acronyms the English model tagged are left
  readable: `Platform team`, `Legal`, `People Operations`, `TIMELINE`, `CISO`, `DOB`, `IP`.
  A tag made only of such words names no one; company names (`Contoso Health`,
  `Dell Technologies`) are still coded.
- A disease named after a person is no longer coded as that person:
  `Parkinson's disease`, `帕金森氏症`.
- When the model tags the letters of a code (`SEC` in `SEC-2026-0419`, a license plate
  `BRT-2291`), the whole code becomes one `[ID_A]` instead of `[ORG_A]-2026-0419`.

## [0.5.5] - 2026-09-19

### Fixed
- US street addresses are found by a rule, so the house number, unit and ZIP code never
  leak: `742 Maple Grove Avenue, Apt 3B, Austin, TX 78704` → `[LOC_A]` (before:
  `742 [LOC_A], [LOC_B], [LOC_C], [LOC_D] 78704`). Needs a house number and a street
  suffix (Avenue, St, Rd...). Works without a model.
- US Social Security numbers (`219-09-9999`) are coded as `SSN`; numbers that can't be
  SSNs (area 000, 666 or 9xx, group 00, serial 0000) are left alone.
- English form fields at the start of a line (`Ticket:`, `Status:`, `Severity:`...) are
  no longer taken for chat speakers.

## [0.5.4] - 2026-09-19

### Fixed
- Taiwan street addresses are found by a rule, not only by the model, so the house
  number never leaks: `地址：桃園市中壢區中央西路二段 76 號 3 樓` → `地址：[LOC_A]`
  (before, only `桃園市` was coded). The rule needs a road and a house number (`號`),
  so `環北路與新生路口` or `第 3 號病床` are left alone. Works without a model.
- Form fields and roles at the start of a line (`申請人：`, `紀錄人：`) are no longer
  taken for chat speakers, so the word `申請人` stays readable throughout the text.

## [0.5.3] - 2026-09-19

### Fixed
- An organization followed by its department (`羅東博愛醫院 家醫科`) gets the same code
  as the organization on its own, in the same text or an earlier message, so one
  hospital no longer shows up as two: `[ORG_B] 家醫科` … `[ORG_B]`.

## [0.5.2] - 2026-09-19

### Fixed
- Multi-line, form-like text (a medical record with 病歷號、身分證、地址... on separate
  lines) no longer hides organizations and places from the models. The models now see
  one line at a time; on a test record, organizations went from 0/4 to 4/4 and places
  from 1/6 to 6/6.
- A single character is no longer coded as an organization or place (`羅[東]博愛醫院`).

## [0.5.1] - 2026-09-19

Test build of the installers, for hands-on checks on an Apple Silicon Mac before 0.6.0.

### Added
- Installers, built and published by GitHub Actions when a `vX.Y.Z` tag is pushed:
  - macOS 14+ (Apple Silicon): `DataFuzzy-x.y.z-arm64.dmg` (ad-hoc signed, not notarized).
  - Linux (x86_64): `DataFuzzy-x.y.z-x86_64.AppImage`, built on Ubuntu 22.04.
  - No models inside; the build fails if a model file ends up in the bundle. Each
    installer is smoke-tested with the real models before the release is created.
- Help → About DataFuzzy: version, license and the licenses of every bundled package.
  The packaging step fails on a license that can't be combined with GPL-3.0.
- App icon.
- `datafuzzy --version` and `datafuzzy --self-test` (headless check of a build).

## [0.5.0] - 2026-09-19

### Added
- Manual marking: select text the detectors missed in a reply, right-click →
  "標記為敏感資料" → person / organization / location / other. Every reply of that code
  file is updated at once, and later input is coded automatically. Marking a person also
  covers their given name on its own; marking a value un-marked before brings back its
  old code.

### Fixed
- A one-character name fragment from the model (`明`) is no longer replaced everywhere
  in the text (it turned `明天` into `[PERSON_B]天`).
- When the Chinese model tags only a surname (`給[顧]秀`), the given name is included.
- New messages always scroll into view, also after un-marking or marking.

## [0.4.1] - 2026-09-19

### Changed
- Higher name recall (measured on a mixed test set: Chinese ~97.6% → ~98.5%, English
  ~99% → 100%, chat logs → 100%):
  - Person names use a lower confidence threshold (0.25) than other entities (0.4).
  - Chinese text gets a second look clause by clause, which only adds people.
  - Chat logs: once one line-start speaker (`王小明：`, `10:23\t王小明\t`, `[10:23] Emma:`)
    is a known person, the other speakers are coded too.

### Added
- Name recall regression test against the real models.

## [0.4.0] - 2026-09-19

### Added
- Un-mark false positives: click a code in a reply to put the original back in every reply
  of that code file. It is never coded again in that file, and text already copied out
  with the old code still restores.
- Code file panel: rename (double-click), delete (right-click) and a code ↔ original preview.
- Restore mode picks the code file that can restore the most codes in the pasted text.

## [0.3.0] - 2026-09-19

### Added
- Chinese NER (`ckiplab/bert-base-chinese-ner`, GPL-3.0, int8 ONNX) for **person,
  organization and location names**, including compound surnames (歐陽娜娜) and
  nicknames (阿明、老王). ~0.2 s load, <10 ms per sentence.
- Mixed Chinese / English text: in auto mode both models run and their results are merged.
- A Chinese given name on its own gets the full name's code (`王小明`, `小明` → `[PERSON_A]`).
- NER decoding supports BIOES tags as well as BIO.

## [0.2.1] - 2026-09-19

### Fixed
- A first or last name on its own now gets the same code as the full name
  (`John Smith` and later `John` / `Smith` → `[PERSON_A]`), in the same input and later ones.
  A part shared by two people (`John` in John Smith and John Doe) is not linked.
  Restoring a linked code gives the full name.

## [0.2.0] - 2026-09-19

### Added
- English NER (`dslim/bert-base-NER`, int8 ONNX via ONNX Runtime) for **person, organization
  and location names**, running fully on-device (~0.2 s load, ~270 MB RAM).
- Every occurrence of a detected name is replaced, and names already in the code file are
  replaced in later inputs even if the model misses them.
- Model manager dialog: download (resumable, SHA-256 verified), delete, first-launch prompt.
  The installer never contains models; downloads come from pinned Hugging Face revisions.
- `DATAFUZZY_MODELS_DIR` to override the model location.
- Inference runs off the UI thread.

## [0.1.0] - 2026-09-19

### Added
- Chat-style desktop app (PySide6) with **Obfuscate** and **Restore** modes.
- Rule-based detection: email, phone (TW / international), Taiwan national ID (checksum),
  credit card (Luhn), IPv4 / IPv6, URL, passwords and API keys / tokens.
- Stable, per-session codes such as `[EMAIL_A]`, `[IP_B]`.
- Code files encrypted with AES-256-GCM using an in-memory key; deleted on window close,
  SIGINT / SIGTERM, and swept on next launch after a crash.
- Language selector (auto / English / Chinese) with CJK-ratio auto-detection.
