# DataFuzzy

[![CI](https://github.com/AquilaWei/DataFuzzy/actions/workflows/ci.yml/badge.svg)](https://github.com/AquilaWei/DataFuzzy/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/AquilaWei/DataFuzzy/graph/badge.svg)](https://codecov.io/gh/AquilaWei/DataFuzzy)
![Version](https://img.shields.io/badge/version-0.7.0.37.32-blue)
![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13-blue)
![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey)
[![License: GPL v3](https://img.shields.io/badge/license-GPL--3.0-green)](LICENSE)

**在本機把文字中的機敏資訊換成代號，之後再一鍵換回來。** 適合把內容貼給外部 AI 或同事之前先「去識別化」。

## TheraNote（職能治療病歷）

本分支加入以 DataFuzzy 為核心的 **TheraNote**：可依學生、月曆日期或地點瀏覽病歷，記錄地點與開始時間，
中英文內容可分別編輯並自動儲存。地點記在學生的基本資訊裡，寫病歷時不用再填；新增病歷會自動帶入這個地點，時段優先使用基本資訊裡設定的「看診時段」（每位學生可設定多個，例如週五 10:00 AM–10:30 AM），沒有設定時沿用該學生最近一次「同一個星期幾」的開始與結束時間（每週兩天不同時段也能各自帶對），沒有同星期幾的紀錄時才用最近一次的開始時間。
開啟病歷時，學生的基本資訊顯示在最上方，下面才是這次的病歷內容。學生換地點後，舊病歷保留當時的地點。
在日期或地點模式新增病歷時，會先選地點，學生清單只列出地點是這裡的學生（日期模式預設為所選日期）。
日期模式的當天清單可切換「依時間」或「依名字」排序，每列最左邊的時間欄醒目標示開始與結束時間。地點模式點地點列出在該地點看過的學生卡片（名字加上 Diagnosis、Age、Grade、Classroom 與看診時段），點學生再看這位學生在所有地點的全部病歷與份數。學生頁的每張病歷卡片右上角會標出當次每個目標的表現（G1 met 綠、G2 not met 紅、not addressed 與未填 -- 灰），滑鼠停在標籤上可看目標全文。今天以前的病歷還有沒填的部分（依服務類型需要的時間、目標表現、活動、記錄、追蹤，記錄與追蹤中英文任一種即可）時，卡片和日期、地點清單會以紅框標示並寫出「缺：時間、追蹤」；再打開這份病歷，上方會用紅字提醒，缺的欄位標題也變紅，填好就消失（剛新增或預約的病歷第一次開啟時不提醒，預約到未來日期的也不算）。開始與結束時間以 AM／PM 顯示與輸入（也接受 14:05 這種寫法）；結束時間預設為開始後 30 分鐘，可自行修改；改版前已有開始時間的舊病歷，第一次開啟時會自動補上開始後 30 分鐘的結束時間（只讀寫時間欄位，不解密病歷內容）。
**課表模式**依啟用學生的「看診時段」排出每週課表（星期 × 開始時間，圓角卡片式課表，今天的星期以藍色標示，每位學生有固定顏色），每個時段可註明「領取教室」（去哪裡找這個孩子），點學生名字看他的所有病歷，修改時段後課表立即更新；當天計畫是 Group 的學生，同一時段（開始和結束都相同）有兩位以上時合併成一張有外框的「Group · N 人」卡片，點裡面的名字一樣打開該學生的病歷；側邊欄列出尚未設定時段的學生。
**整天取消與預約異動**：課表上在週一到週五的標題按右鍵，選 School Not in Session、Therapist Absent 或 Unavailable Student，再從下拉選單挑未來一個月內的那一天，勾選學生（預設全選，勾選的列是藍底白勾、沒勾的是灰字空框，也可按「全選」「全不選」），就會替每位學生的時段新增該原因的病歷（地點、開始與結束時間照看診時段）。那天已經有這些學生的病歷時，會列出來讓你勾選哪些延到下一週，沒勾的會被取代（刪除，無法復原）。日期模式選今天或之後、有病歷的一天，上方會出現「預約延期」和「預約取消」：延期可選延後 1–8 週並勾選要延的病歷；取消先選原因，可勾「先把預約延期」再選週數（原本那天改成取消原因的病歷），不勾就直接取代，沒勾選的病歷照舊。學生計畫完成後，可在名單上按右鍵「停用學生」，停用的學生不出現在課表、排在名單最後，病歷仍保留。
**設定**（側邊欄左下角，或 macOS 選單 TheraNote → 設定…，⌘,）可切換介面語言：中文或 English，切換後視窗立即換成新語言，下次開啟也沿用。
病歷預覽跟著介面語言：中文介面優先顯示中文病歷，English 介面優先顯示英文病歷（沒有該語言版本時顯示另一種），開啟病歷時也先停在該語言的分頁。
每份病歷另有「活動」欄記錄當天的治療活動與手段，只留在本機、不參與匯出與貼回。活動欄會隨內容自動長高，整頁（基本資訊、活動、病歷）可上下捲動，內容再多也不會擠壓下方的病歷；對照兩份病歷時，兩邊的活動欄同高。
在病歷卡片或日期清單上按右鍵可刪除病歷（警告視窗預設是「取消」，要按「刪除」才會刪掉），日期清單的右鍵選單也能「複製英文病歷」；在學生名單上按右鍵可刪除學生與其所有病歷（都會先警告，無法復原）。學生姓名、病歷日期填錯時，按旁邊的 ✎ 修改。點兩下「中文」或「English」分頁可複製該語言的記錄與追蹤。編輯病歷時按「對照其他病歷」，可從最近的上一次往前挑一份同一位學生的病歷，並排顯示在右邊；學生基本資訊仍留在最上方，兩份病歷的日期、時間、活動與內容逐列對齊。同一位學生同一天可以有多份病歷（例如上午、下午各一次）。按「預約下次治療」會依學生資料的每週治療時段，新增下一個最近時段的 Direct Therapy Time 病歷（例如時段是 Tue 9:00–9:30 → 下一個星期二 9:00–9:30；Individual 或 Group 依學生資料的計畫），並和原本那份左右對照；重複按不會多出第二份。學生資料還沒填每週時段時不會預約，會以紅字提醒先完成學生資料。這個按鈕只出現在這位學生最新的一份病歷上。下拉選單和日期欄只能點擊修改，滑鼠滾輪滑過時會捲動頁面，不會誤改選項。
**Excel 匯出**有兩種模式。**交接模式**依學校表單格式產生檔案：選日期區間後，用「地點 → 學生」下拉選單把要匯出的學生加入名單（或「加入此地點全部」），
每位學生一個檔案（`姓名-開始日期至結束日期.xlsx`），只含所選地點的病歷，每次一列：日期、時段（如 9:30-10:00）、Session Type（模式＋服務類型，如 `Individual - Direct Therapy Time`）、活動、Comment（英文記錄；有追蹤時空一行接 `* **Follow-up:** …`），以及每個目標一欄的分數（Goal 1、Goal 2…，欄數依學生的目標數量增減；從 met、not met、not addressed 選一個，沒選的顯示 --）。期間內跨了新的 IEP/504 日期或新學年時，同一個檔案會分成多個頁籤，各用當時的計畫日期與目標，頁籤名稱如 `2026-2027_IEP 10∕29∕26`。表頭的 Frequency 下一行是 Service type（`Group` 或 `Individual`，依那份計畫）。**Progress Report 模式**選一個日期，產生 `Progress Report-日期.xlsx`：每個地點（依基本資訊的地點）一個分頁，列出所有啟用中學生在那天有效計畫的每個 goal（Name、Goal、Progress 三欄，有三個 goal 就三列，名字合併成一格），Progress 欄先填入 goal 原文方便直接修改。匯出資料夾設定一次即會記住。
交接模式匯出前會檢查所選學生的病歷：有缺時間、目標表現、活動、記錄、追蹤，或只有中文還沒有英文的，**不會匯出**，改列出「有病歷還沒填完整」清單（見下方 ACE 填寫檔）。
每份病歷在時間下方選 **模式**（Individual 對應 ACE 的 Direct Time、Group 對應 Group Time）和 **服務類型**（ACE 的名稱，預設 Direct Therapy Time）。Group 只能選 Absent Student、Direct Therapy Time、Make-Up、School Not in Session、Therapist Absent、Unavailable Student；Individual 除了這些，還有 Consult、Collaboration、Home Program、IEP Meeting/Meeting、Progress Report、Scheduling、Annual IEP Report、Evaluation、Re-Evaluation、Screen、Student Observation（舊病歷是 Group 但類型不在 Group 清單裡的，開啟時自動改成 Individual 的同一類型）；Grade 是 Pre-School 的學生，Individual 另有 No-Show（之後 Grade 改了，已經是 No-Show 的病歷仍保留）。下方顯示哪些欄位依服務類型而定：

| 服務類型 | 下方顯示 |
|---|---|
| Direct Therapy Time、Make-Up | 目標表現、活動、中英文**記錄**與**追蹤**、Underlying deficit（Visual Motor Coordination 或 Sensory Processing） |
| Evaluation、Re-Evaluation、Screen、Student Observation、Unavailable Student、Collaboration | 只有中英文記錄 |
| 其他 | 不顯示 |

學生模式的病歷卡片（地點旁）和日曆模式的清單（名字右側）都會顯示這份病歷的模式＋服務類型，例如 `Individual - Direct Therapy Time`。已經有內容的欄位不會因為換類型而被藏起來；清空後游標離開，才依目前的類型隱藏。記錄框按右鍵「移到追蹤」可把選取的文字搬到追蹤。舊版病歷會自動轉換：individual、group 變成該模式的 Direct Therapy Time，consult、collaboration、make up 變成 Individual 的同名類型。第一次開啟新版時，記錄裡以 `Follow-up:`、`* **Follow-up:**`、`F/U:`、`追蹤：`、`Plan:`、`Next session`、`下次` 等開頭的段落會列成清單，勾選後才搬到追蹤（之後可從 TheraNote 選單「重新檢查 Follow-up…」再做一次）。
學生頁姓名旁或病歷上方的「基本資訊」可填地點、Diagnosis、Age、Grade（下拉選 Pre-School、K、1–12；舊資料依內容自動對應，例如 `Pre-K` → Pre-School、`3rd` → 3，認不出的保留原文）、Classroom、Case manager、MA billing（勾選表示這位學生的治療走 MA billing）、Service plan、School year 與 Goals（一個目標一列，可自行新增或移除），匯出時自動填入表頭。每份 Service plan 一列一項：Plan type（IEP 或 504，預設 IEP；504 匯出成 504 Date）、Date（從日曆選計畫開始日期）、Service type（Individual 或 Group，預設 Individual）、Frequency（每月治療分鐘數，以 30 分鐘為單位選，匯出成 `30 mins/month`；Pre-School 學生改填次數、天數、單位三個下拉，也可直接打字，匯出成 `1 times per 7 days, 2 units`）。IEP/504 快到期時按「＋ 新的計畫」填入新的日期、Frequency 與目標，舊的計畫連同目標都會保留，可從下拉選單切換顯示；每份病歷依它的日期使用當時有效的計畫目標。基本資訊沒填完整的啟用中學生（缺地點、Diagnosis、Age、Grade、Classroom、Case manager、IEP/504 日期、Frequency、Goals 或看診時段），在學生名單上會以橘色加 ⚠ 標示，名單下方寫出共有幾位；滑鼠移到名字上可看缺哪些，右鍵選「編輯基本資訊…」直接補齊，補好後標示即消失。打開基本資訊視窗時，最上方會寫出還缺哪些，沒填的欄位名稱也以橘色加 ⚠ 標出，邊填邊更新。

```bash
uv sync
uv run theranote
# 也可用 uv run datafuzzy 或 uv run python -m datafuzzy.ot
```

- **解鎖**：macOS 先以 Touch ID 或登入密碼通過系統驗證，再從 Keychain 取得金鑰；
  未公證的 App 首次取用鑰匙圈時可能另有系統提示。Linux 使用 Secret Service；新資料庫在
  沒有可用鑰匙圈時改由使用者設定密碼。取消或驗證失敗不會開啟病歷；請保管密碼與系統鑰匙圈。
- **匯出 → 貼回**：選日期區間匯出，學生姓名會強制換成代號，其他人名由本機偵測器處理；
  每份病歷的記錄與追蹤之間有一行 `--- FOLLOW-UP ---`，翻譯時請保留，貼回時依它拆回兩格（找不到時整段放進記錄並提醒）。
  沒有記錄也沒有追蹤的病歷（例如 Absent Student）不會匯出。
  複製文字後保留分隔標頭，將修正或翻譯的文字貼回。程式檢查標頭、還原姓名並存為英文版，
  覆蓋前會確認。代號對應表隨病歷加密保存，重開仍可貼回。
- **學生姓名**：新增學生時分成「名」（必填）和「姓」（選填，用來區分同名的學生）。
  匯出時以名為主換代號，病歷寫「Emma」貼回就是「Emma」，寫全名「Emma Wang」才還原成全名。
  舊學生的姓名整個存在「名」欄，按 ✎ 把姓移到「姓」欄後才會照這個方式處理。
- **ACE 自動填寫**：側邊欄「ACE 填寫檔」從下拉選單選一週（週一到週日，一次只能一週，預設本週；可選前 8 週到後 2 週），存成 `TheraNote-ACE-<週一>.json`，存放資料夾按「選擇資料夾…」設定一次即會記住（沒設定時存到「下載」）。
  存檔前若有病歷還沒填完整（缺英文、缺時間、Group 缺開始時間，Pre-School 學生的病歷 KeepCurrent 需要開始時間），**不會存檔**，
  改在主視窗旁開一個「有病歷還沒填完整」清單（日期、時間、學生、缺什麼）：點兩下就打開那份病歷補齊，清單一直留著，
  補好的會即時標成「✓ 已補齊」；全部補齊後按「回到 ACE 填寫檔」重新存檔（Excel 交接也一樣，按「回到 Excel 匯出」，日期和學生名單都會保留）。
  Consult 無法靠修改病歷補齊，不擋存檔，那格照舊標「要手動」。存好或寫入失敗都會跳出提醒，存好後視窗自動關閉。
  再用 Chrome 擴充功能（repo 的 `chrome-extension/`）在 ACE Portal 的 Therapist's Accountability 週表逐格填寫：
  學生依完整姓名在 ACE 清單裡找（TheraNote 沒填姓、整個名字寫在名字欄也找得到），
  面板按「填這一格」會打開該學生那天的 Edit Therapist Time 視窗並填好 Direct／Group／Indirect，
  **由你檢查後自己按 Save Changes**（按 Cancel 會標記為跳過），存好才換下一格。
  依服務類型填的內容與 `src/datafuzzy/ot/ace_mapping.py` 一致：Direct Therapy Time／Make-Up 填分鐘、時間、
  Comments on Log（英文追蹤）、Data Towards Goals（英文記錄）、Underlying Deficits，Group 另填 Group 與 Group Size；
  Group 字母以整週排序：依日期、開始時間從 A 依序往後（週一 A、B，週二接著 C…），同一天同一開始時間的 Group 病歷共用同一個字母，下一週的檔案重新從 A 開始（超過 26 組時那一組標「要手動」）；
  Collaboration、Home Program、IEP Meeting/Meeting、Progress Report、Scheduling 只填 Indirect 該類型一列（分鐘數＝結束減開始），不加 Documentation；
  Unavailable Student 的分鐘數一律填 0（不論病歷時間）。Direct Therapy Time、Make-Up、Absent Student、Unavailable Student、School Not in Session、Therapist Absent 每份病歷加 Documentation 5 分（同一天兩份病歷就兩列），MA billing 學生的治療再加 MA ACCESS Billing 5 分；
  Annual IEP Report、Evaluation、Re-Evaluation、Screen、Student Observation、No-Show 不加 Documentation。
  No-Show 填在 Direct Time（ACE 名稱 `No Show`），分鐘數＝結束減開始。
  學生當天的計畫是 Group、但治療病歷是 Individual 時，改填在 Group Time，和同一天同一開始時間的 Group 學生同一組（同一個字母）。
  Group Size 填那一組**有上課**（Direct Therapy Time、Make-Up）的人數，例如同時段兩位都上課就填 2，只有一位就填 1；
  沒上課的（Absent、Unavailable 等）只填 Group，不填 Group Size，掃描比對也不管它；計畫是 Individual 的學生不在 Group Time，不填 Group 也不填 Group Size。
  同一組裡只有一位學生有上課時，那位學生的治療不加 MA ACCESS Billing；同時段有其他學生一起上課時，MA billing 學生照常加。
  這種「一個人上 group」的治療，**病歷本身**的中英文追蹤第一行會自動加上 `No appropriate student to group with.`：
  每次病歷或基本資訊存檔時，系統都會重新檢查那天同一開始時間的病歷，之後新增了同時段的 Group 病歷，這行就自動拿掉，
  那位學生改了時間、刪掉或延期時也會再加回來。ACE 的 Comments on Log 直接用英文追蹤（已含這句），不另外再加；
  送去翻譯的中文不含這句，貼回後會自動補上；只有這句的追蹤仍算「還沒填追蹤」。
  當天計畫是 Group 的學生，Absent Student、School Not in Session、Therapist Absent、Unavailable Student
  即使病歷是 Individual，也填在 Group Time，和同一時間的組同一個 Group。
  Consult、缺英文、缺時間的格子會標「要手動」，不自動填；週次不對、名單找不到學生時也會停下。
  ACE 清單裡有兩位以上同名同姓的學生時，掃描會停在那一格，面板列出每一位（ACE 那一列的其他欄位，例如學校、年級）：
  先按「在 ACE 打開檢查」確認，再按「就是這位」，掃描會用你選的那一位重新檢查這一格，再繼續往下；這次載入的填寫檔裡，這個名字都用你選的那一列。
  按「先不選」則這個名字的格子標成「需選人」、這次掃描不再問，輪到那一格時再請你選。載入別週的檔案時會再請你選一次。
  選好填寫檔後會**自動先掃描 ACE**（ACE 顯示的週要和檔案相同，不同時請切換週次後按「掃描 ACE」）：ACE 已經有資料的格子會打開讀取、和填寫檔比對後按 Cancel 關閉（不改任何資料），已經填過且一致的標成「已完成」，空的格子是「待填」，**只有 ACE 已有資料但和 TheraNote 不同的**標成「需確認」並列出哪裡不同，面板上方會寫出共幾格，輪到時讓你選擇覆蓋或保留；可以隨時再按「掃描 ACE」重新比對。
  面板的「從 [週幾] 開始填」可以選從這週的哪一天開始：自動往下一格時只找那一天以後的格子，選好就打開那天第一個待填的格子；更早的格子變灰色，仍可在清單點開手動處理。在清單上點任一格，就會自動在 ACE 打開那一格的視窗方便檢查（不填任何資料），看完按 Cancel；再點別格會先關掉前一個。
  已在 ACE 打開檢查的那一格按「填這一格」，直接在同一個視窗填，不重開。
  ACE 那格已有資料時，會跳出對話框，左右並排「ACE 現在」和「TheraNote（準備填入）」逐欄對照，黃底標出不同的地方（只有 ACE 有、取代後會刪除的資料，或 ACE 沒有、取代後會新增的也會標出）；選「取代成 TheraNote 的資料」會先刪掉 ACE 視窗裡原有的資料再填入（按 Save Changes 才真的刪除，按 Cancel 原資料不變；已核准而 ACE 不讓刪的資料會停下請你手動處理），選「保留 ACE 原本的資料」會按 Cancel 關掉 ACE 視窗、不改任何資料，這格標記為跳過。
  每處理完一格（存好、按 Cancel、跳過或保留），面板會自動在 ACE 打開下一個「待填」或「需確認」的格子（等週表重新載入後才找），不用自己一個個找。面板可以拖曳標題列移動，位置會記住。
  安裝：Chrome 開 `chrome://extensions` → 開啟「開發人員模式」→「載入未封裝項目」→ 選 `chrome-extension/` 資料夾
  （Chrome 直接使用這個資料夾，請勿搬動；更新後在 `chrome://extensions` 按重新載入）。擴充功能的圖示和版本號與 TheraNote 相同。
  面板平常不顯示，在 ACE 頁面點工具列上的 TheraNote 圖示才打開，再點一次或按 ✕ 關閉。
  擴充功能只在 acestudentcare.com 和 mykeepcurrent.com 上執行、不連線到其他地方；填寫檔與進度只放在瀏覽器記憶體，關掉 Chrome 就清除。
  **填寫檔含學生姓名與英文病歷且未加密，填完請刪除。**
- **KeepCurrent 自動填寫（Pre-School 學生）**：同一份「ACE 填寫檔」也會存進 Grade 是 Pre-School 的學生的病歷。
  在 KeepCurrent 的 Dashboard 點工具列的 TheraNote 圖示，選填寫檔，按「開始」：擴充功能依名字找出每位學生的
  「+ Create Service History」（以名字比對、不分大小寫，TheraNote 只有名字也找得到；Dashboard 上有同名的學生時，
  有姓氏就用姓氏區分，分不出來會警告並用黃框標出那幾位，請自己判斷點正確那位的連結，打開後才自動填入），一筆一筆打開表單填好後停下，**勾好 Routines（和需要的 Treatment Keys）、檢查後自己按 Save**；
  存好會自動打開下一筆，不存就按「跳過」。

  | TheraNote 類型 | Service Application Type | Direct Time | 其他 |
  |---|---|---|---|
  | Direct Therapy Time／Make-Up | D - Direct／DM - Direct Session | 結束減開始 | 勾當天計畫裡分數為 met、not met 的 IEP 目標；Strategies 勾 Verbal/Visual Redirection、Verbal/Visual Prompting；Description 填英文 comment；Student Progress 選 PR - Progressing |
  | Absent Student、No-Show／Therapist Absent／School Not in Session／Unavailable Student | SA／PA／School Closed／SNA | 0 | Description 填該類型的名稱 |

  每筆都填 Session Date、Session Type、Title（Occupational Therapist）、Start Time（End Time 由網站算），並勾 Include Session Note；
  Attendance、Staff Note 不動。其他類型（Collaboration、Scheduling…）不會填進 KeepCurrent。
  IEP 目標依文字比對 KeepCurrent 的勾選項，明確對上的才勾；不確定的面板會標「需確認」並寫出最像的一項。
  **避免重複填寫**：打開每一筆的表單前，先讀那位學生的 Sessions → View All Session Notes，找同一天的 Occupational Therapy，
  再打開它看 Start Time 和 Direct Time：都相同就標「已存在」並跳過；同一天但時間或時長不同（或讀不到）就標「需確認」停下來，
  由你選「照樣填寫」或「跳過」。只讀取、不改 KeepCurrent 的任何資料。
- **資料位置**：macOS 為 `~/Library/Application Support/TheraNote/theranote.db`，
  Linux 為 `~/.local/share/TheraNote/theranote.db`（遵循 `XDG_DATA_HOME`）。
  可用 `THERANOTE_DB=/path/to/charts.db uv run theranote` 指定其他資料庫。
  病歷與代號表會持久保存，日期及識別編號仍可讀；備份時也須保留對應的鑰匙圈金鑰或密碼。
- **模型**：解鎖後從 TheraNote 選單開啟原有模型管理。匯出前請檢查遮蔽結果，真實模型的姓名辨識仍須實機驗收。

`uv run theranote --version` 顯示名稱與版本；`uv run theranote --self-test` 執行不取用個人
鑰匙圈的暫存病歷往返檢查。原 DataFuzzy 介面保留於 `uv run python -m datafuzzy`，下方原有
模糊化／還原功能說明適用於該介面。

![demo](docs/assets/demo.gif)

## ✨ DataFuzzy 核心與原介面功能

- 🔒 **完全本機處理** — 文字不會離開你的電腦
- 🏷️ **可還原的代號** — `alice@acme.com` → `[EMAIL_A]`；同一個值永遠是同一個代號
- 🔁 **跨文本還原** — 貼回任何含代號的新文字，自動選出對應的代號檔並換回原文
- 🗂️ **代號檔管理** — 命名、預覽對應表、刪除；誤判的代號點一下就能取消標記
- ✍️ **手動補標記** — 模型漏掉的名字，選取後按右鍵就能標記，所有回覆與之後的輸入都會替換
- 🧹 **關閉即刪除** — 代號檔加密暫存，軟體關閉（或被中止）時全部刪除
- 🧠 **個資辨識** — 本機模型（[OpenAI Privacy Filter](https://huggingface.co/openai/privacy-filter)）辨識人名、地址、日期、帳號與各種編號；同一個值在全文與後續輸入都換成同一代號
- 🏢 **只遮個人資料** — 公司、醫院、地名、疾病、藥名、部門都保留原字，文字仍然讀得懂
- 👤 **只處理人名模式** — 範圍選「只處理人名」時，只替換人名，其他都保留
- 🌏 **中英文** — 中文人名另用 CKIP 中文模型；中文夾英文名另用多語模型（XLM-RoBERTa）依上下文判斷，沒空格、小寫或拼音名（`跟Jason說`、`跟jason說`、`Wei-Ting說好`）也抓得到，`June跟May的報告` 則不會誤遮；聊天紀錄（`張明：好的`、LINE 匯出）的說話者也會一併代號化

目前可偵測：

| 類別 | 代號 | 範例 |
|---|---|---|
| 人名 | `PERSON` | `王小明`、`歐陽娜娜`、`John Smith`、`Wei-Chuang Huang`（需安裝模型）；中文裡的英文名 `Wei-Ting`、`jason`（需安裝中英夾雜模型）；中文裡的常見英文名 `Kevin`、`Emily Chen`（不需模型） |
| 日期（含生日） | `DATE` | `1968/03/14`、`7 May 1987`、`October 12, 2026`（需安裝模型） |
| 地址 | `LOC` | `桃園市中壢區中央西路二段 76 號 3 樓`、`742 Maple Grove Avenue, Apt 3B, Austin, TX 78704`、`18 Birchwood Lane, Leeds LS6 2AB` |
| Email | `EMAIL` | `bob@corp.io` |
| 電話 | `PHONE` | `0912-345-678`、`+886 912 345 678`、`(02) 2345-6789` |
| 身分證字號 | `TWID` | `A123456789`（驗證檢查碼） |
| 美國社會安全碼 | `SSN` | `219-09-9999`（排除無效號段） |
| 帳號 / 編號 | `ID` | 病歷號 `MR-20260912-0457`、保單號、銀行帳號、護照號碼（需安裝模型） |
| 信用卡 | `CARD` | `4111 1111 1111 1111`（Luhn 驗證） |
| IP | `IP` | `10.0.0.8`、`2001:db8::1` |
| 網址 | `URL` | `https://intra.corp.local/wiki` |
| 密碼 / 金鑰 | `SECRET` | `密碼：xxx`、`sk-…`、`AKIA…`、JWT |

## 🚀 快速開始

### 安裝檔（一般使用者）

本分支建置下列 TheraNote 安裝檔，仍待實機驗收，尚未發佈；先前 DataFuzzy 正式版見
[**Releases**](https://github.com/AquilaWei/DataFuzzy/releases/latest)。

| 平台 | 檔案 | 安裝 |
|---|---|---|
| **macOS 14+**（Apple Silicon） | `TheraNote-<version>-arm64.dmg` | 打開 `.dmg` → 把 **TheraNote** 拖進「應用程式」 |
| **Linux**（x86_64） | `TheraNote-<version>-x86_64.AppImage` | `chmod +x TheraNote-*.AppImage && ./TheraNote-*.AppImage` |

- **Mac 第一次開啟**：App 沒有 Apple 付費簽章，macOS 會擋下並顯示「無法驗證」。到 **系統設定 → 隱私權與安全性**，在下方按 **強制打開**（只需一次）。或在終端機執行：
  ```bash
  xattr -dr com.apple.quarantine /Applications/TheraNote.app
  ```
- **Linux**：若系統沒有 FUSE，改用 `./TheraNote-*.AppImage --appimage-extract-and-run`
- 安裝檔**不含模型**；下載的 `SHA256SUMS.txt` 可用來驗證檔案

### 從原始碼執行（開發者）

**需求：** Python 3.12+、[uv](https://docs.astral.sh/uv/)

```bash
git clone https://github.com/AquilaWei/DataFuzzy.git
cd DataFuzzy
uv sync
uv run theranote
```

**第一次解鎖後**會跳出「模型管理」，按 **下載** 取得個資偵測模型（約 945 MB）、中文人名模型（約 103 MB）與中英夾雜人名模型（約 578 MB），只需一次。之後可從選單 **TheraNote → 模型管理…** 新增或刪除。不下載也能記錄病歷；學生姓名仍會強制遮蔽，但其他人名的辨識較有限。只用中文或只用英文的話，可以不裝中英夾雜模型。三個模型都載入後，記憶體高峰約 **1.4–2.1 GB**（含從模型檔映射、系統可回收的權重）；長文件會分段處理，不會再往上長太多。

![模型管理](docs/assets/model-manager.png)

| 環境變數 | 用途 | 預設 |
|---|---|---|
| `DATAFUZZY_MODELS_DIR` | 模型存放位置 | macOS `~/Library/Application Support/DataFuzzy/models`<br>Linux `~/.local/share/DataFuzzy/models` |

## 📖 原 DataFuzzy 介面使用方式

1. **模糊化**：選「模糊化」→ 代號檔選「＋ 新代號檔」→ 貼上文字 → **⌘/Ctrl + Enter**
   ```
   王小明明天跟台積電的陳大華開會，會後小明再寄信給 John Smith
   → [PERSON_A]明天跟台積電的[PERSON_B]開會，會後[PERSON_A]再寄信給 [PERSON_C]
   ```
2. **還原**：選「還原」→ 貼上含代號的文字（會自動選出能還原最多代號的代號檔，也可手動改選）
   ```
   [PERSON_A] 已與 [PERSON_C] 確認
   → 王小明 已與 John Smith 確認
   ```
3. 點回覆旁的 **複製** 即可取用結果。
4. **誤判**：點回覆中的代號 →「取消標記」，原文會放回所有回覆，這個代號檔之後也不再替換它；先前已複製出去的代號仍可還原
5. **漏掉**：在回覆中 **選取** 漏掉的文字 → **右鍵** →「標記為敏感資料」→ 人名 / 組織 / 地點 / 其他。這個代號檔的所有回覆立即替換，之後的輸入也會自動替換；標記人名時，單獨出現的名（`美玲`）也一併替換

   ![mark](docs/assets/mark-menu.png)
6. **管理代號檔**：右側清單 **雙擊** 重新命名、**右鍵** 刪除，下方預覽「代號 ↔ 原文」對應表

![screenshot](docs/assets/screenshot.png)

**範圍**選「全部敏感資料」會替換上表所有類別；選「只處理人名」只替換人名，Email、電話、地址、日期等都保留原字。

**語言**選「自動偵測」時，文字含中文就加用中文人名模型；選 English 則不用中文人名模型。個資偵測模型一律使用；中英夾雜模型在文字含中文時使用，只取它找到的英文名。

## 🛡️ 隱私與安全

- 所有偵測與替換都在本機執行；**唯一會連網的是你按下「下載模型」時**
- 模型鎖定固定版本並以 SHA-256 驗證。個資偵測與中文人名模型直接從 Hugging Face 下載；中英夾雜模型的原作者沒有提供 ONNX 格式，由本專案轉換後放在 [GitHub Release `models-v1`](https://github.com/AquilaWei/DataFuzzy/releases/tag/models-v1)（`tools/export_xlmr.py` 可重現同樣的檔案）
- 代號檔存於系統暫存目錄 `datafuzzy-<pid>/`，以 **AES-256-GCM** 加密，金鑰只存在記憶體
- 關閉視窗、`Ctrl+C`、`SIGTERM` 都會刪除代號檔；若程式被強制結束，下次啟動時自動清除殘留
- TheraNote 的診斷記錄 `~/Library/Logs/TheraNote/theranote.log` 只寫程式結束的原因（錯誤訊息與程式位置），不含病歷內容，不會傳出這台電腦

## ⚠️ 已知限制

- **公眾人物不遮**：英文文字中，新聞語境裡的名人（`Apple hired Steve Jobs`）視為公開資訊而保留；同名的一般人（`our intern Tim Cook`）會依上下文判斷替換，但非常有名的名字偶爾仍會被當成名人（中文模型則一律替換）
- 單獨出現、同時也是地名的英文名字（`assigned to Chris by Jordan`）偶爾會漏掉
- 中文裡的英文名另外用常見英文名名單比對：名單中的字（`Grace`、`Mark`、`Ruby`）夾在中文裡一律當人名，所以 `Grace period是三十天`、`Hello Kitty` 會被誤遮；名單外的英文名只靠模型。純英文的句子不使用名單
- 公司、醫院、地名不替換；若需要遮，選取後按右鍵手動標記
- 單獨出現的名或姓會沿用全名的代號（`John Smith`、`John` → `[PERSON_A]`；`王小明`、`小明` → `[PERSON_A]`），還原時一律還原成全名；一個名字一旦在代號檔中連到某人，之後出現同名的另一人也不會改變
- 中文只連結「名」，單獨的姓（`王先生`）不連結；中文模型以繁體中文訓練，簡體中文效果可能較差
- 所有日期都會替換（含聊天時間戳記、到職日），不只生日
- 人名仍可能漏掉（約 1–2%）：送出前請快速看一下，漏掉的選取後按右鍵補標記

## 🏗️ 架構

```mermaid
flowchart LR
    A[輸入文字] --> B{語言偵測}
    B --> C[規則偵測器<br/>regex + 英文名名單]
    B --> D[個資偵測 Privacy Filter<br/>+ 中文人名 NER<br/>ONNX Runtime]
    C --> E[合併重疊區段]
    D --> E
    E --> K[同名全文替換<br/>+ 已知名稱]
    K --> F[代號對應<br/>Session]
    F --> G[模糊化文字]
    F <--> H[(加密代號檔<br/>關閉即刪)]
    L[點代號取消標記] -.-> F
    M[選取文字補標記] -.-> F
    I[含代號文字] --> R[自動推薦代號檔]
    R --> F
    F --> J[還原文字]
```

```
src/datafuzzy/
├── core/            # 與 UI 無關的邏輯
│   ├── detect/      # 偵測器：regex、英文名名單、Privacy Filter、NER（ONNX）
│   ├── models/      # 模型清單、下載、驗證
│   ├── mapping.py   # 代號產生與還原
│   ├── store.py     # 加密暫存與清除
│   └── pipeline.py  # 串接偵測與代號
├── ui/              # PySide6 介面
├── models_manifest.json  # 可下載的模型（網址、大小、SHA-256）
└── given_names.txt       # 常見英文名（tools/update_names.py 產生）
packaging/           # PyInstaller 設定、.dmg / AppImage 打包、第三方授權清單
```

## 🗺️ Roadmap

- [x] 0.1 — 規則偵測、代號對應、加密暫存、對話介面
- [x] 0.2 — 模型下載管理 + 英文 NER（`dslim/bert-base-NER`）
- [x] 0.3 — 中文 NER（`ckiplab/bert-base-chinese-ner`）、中英混合文字
- [x] 0.4 — 代號檔管理（命名、預覽、自動推薦）、誤判取消標記
- [x] 0.5 — 手動補標記漏掉的名字、人名召回率提升
- [x] 0.5.1 — Mac `.dmg` / Linux AppImage（不含模型，安裝後下載），推 tag 自動發佈
- [x] 0.6 — 改用個資專用模型（`openai/privacy-filter`）、只遮個人資料、「只處理人名」模式
- [x] 0.7 — 中文夾英文名：中英夾雜人名模型（`Davlan/xlm-roberta-large-ner-hrl`）與常見英文名名單

## 🤝 參與貢獻

```bash
uv sync                  # 安裝含開發工具的環境
uv run pytest            # 執行測試
tools/test_arm64.sh      # 在 arm64 + 8GB 限制的容器中測試（模擬 Apple Silicon）
uv run tools/update_manifest.py  # 更新模型版本後重新產生 models_manifest.json
uv run tools/export_xlmr.py      # 重新轉換中英夾雜模型（上傳到 release models-v1）
uv run tools/update_names.py     # 重新產生英文名名單 given_names.txt
packaging/build_appimage.sh      # 打包 Linux AppImage → dist/
packaging/build_dmg.sh           # 打包 Mac .dmg（需在 macOS 上執行）→ dist/
```

**發佈：** 推送 tag `vX.Y.Z` 後，GitHub Actions 會在 macOS（Apple Silicon）與 Ubuntu 22.04 上打包，用真實模型跑 `--self-test` 驗證安裝檔，再建立 GitHub Release。

模型相關測試需要本機有對應的模型（在 App 內下載，或先跑 `tools/update_manifest.py`），否則會自動略過；CI 一定會下載並執行。

- **Commit 格式：** `<type>: <description>`（英文），type 為 `feat` `fix` `docs` `style` `refactor` `perf` `test` `chore`
- **版號：** `MAJOR.MINOR.PATCH` — 新功能測試通過升 MINOR，bug 修正升 PATCH；變更記錄於 [CHANGELOG](CHANGELOG.md)

## 📄 授權

Copyright (C) 2026 AquilaWei，採用 [GPL-3.0-or-later](LICENSE)。

| 模型 | 授權 | 下載來源（ONNX） |
|---|---|---|
| [`openai/privacy-filter`](https://huggingface.co/openai/privacy-filter) | Apache-2.0 | 同左（官方 q4 ONNX） |
| [`ckiplab/bert-base-chinese-ner`](https://huggingface.co/ckiplab/bert-base-chinese-ner) | GPL-3.0，© CKIP Lab | [`Xenova/bert-base-chinese-ner`](https://huggingface.co/Xenova/bert-base-chinese-ner)（int8） |
| [`Davlan/xlm-roberta-large-ner-hrl`](https://huggingface.co/Davlan/xlm-roberta-large-ner-hrl) | AFL-3.0，© David Adelani | 本專案轉換：[release `models-v1`](https://github.com/AquilaWei/DataFuzzy/releases/tag/models-v1)（int8） |

模型不隨程式散布，由使用者在 App 內自行下載。英文名名單取自美國社會安全局（SSA）的[新生兒名字資料](https://www.ssa.gov/oact/babynames/)（公有領域）。安裝檔內附的第三方套件授權（Qt 以 LGPL-3.0 動態連結）可在 App 的 **說明 → 關於 TheraNote** 查看。
