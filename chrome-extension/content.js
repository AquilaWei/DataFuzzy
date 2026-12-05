// The panel at the right of ACE Portal, shown and hidden by the toolbar button: load a
// TheraNote ACE fill-in file, then fill its cells one at a time. Each fill stops with ACE's own
// window open for the user to check and save (or cancel); nothing is saved without them. The
// file and the progress stay in chrome.storage.session, in memory only, until "Clear" or the
// browser quits.
(() => {
  "use strict";
  const FORMAT = "theranote-ace/2";
  const FORMATS = ["theranote-ace/1", FORMAT]; // 2 only added the charts for KeepCurrent
  const KEY = "theranoteAce";
  const PROBLEMS = {
    manual_type: "Consult：ACE 沒有對應類型，請手動填",
    no_english: "還沒有英文記錄或追蹤",
    no_times: "缺開始／結束時間",
    no_group: "Group 病歷缺開始時間，無法分組",
    too_many_groups: "這週超過 26 組（Group Z 之後），請手動選 Group",
  };
  const STATUS = {todo: "待填", filling: "填寫中", saved: "已存", skipped: "跳過", problem: "要手動",
    done: "已完成", check: "需確認", pick: "需選人"};
  const WAITING = ["todo", "check", "pick"]; // the cells still to go through, one by one

  // {file: {...}, status: [..per cell], notes: [..per cell], current: index,
  //  startDay: "2026-11-11", the day to fill from (cells before it are left for the user),
  //  picks: {"amy chen": 1}, which of several ACE rows of a name the user chose, for this file only}
  let state = null;
  let scanning = false;

  // --- talking to page.js ----------------------------------------------------------

  let nextId = 1;
  const waiting = new Map();
  window.addEventListener("message", (event) => {
    const msg = event.data;
    if (event.source !== window || !msg) return;
    if (msg.theranoteAce === "reply" && waiting.has(msg.id)) {
      const {resolve, reject} = waiting.get(msg.id);
      waiting.delete(msg.id);
      msg.ok ? resolve(msg.value) : reject(new Error(msg.error));
    } else if (msg.theranoteAce === "closed") {
      windowClosed(msg.saved, msg.viewed);
    }
  });

  function ask(op, args) {
    const id = nextId++;
    return new Promise((resolve, reject) => {
      waiting.set(id, {resolve, reject});
      window.postMessage({theranoteAce: "request", id, op, args}, location.origin);
    });
  }

  // --- state -------------------------------------------------------------------------

  // The extension was reloaded or updated while this page stayed open: this copy of the panel
  // can no longer reach it.
  const STALE = "TheraNote 擴充功能已更新或重新載入，請重新整理這個 ACE 頁面（⌘R）再繼續。";
  const stale = (error) => /context invalidated/i.test(String(error && error.message));

  // chrome.storage.session, once the background worker has let this page use it (it may not
  // have started yet after the browser starts).
  async function session(use) {
    try {
      return await use(chrome.storage.session);
    } catch (error) {
      if (stale(error)) throw new Error(STALE);
      await chrome.runtime.sendMessage({theranoteAce: "allow"}); // wakes the worker, which allows it
      return use(chrome.storage.session);
    }
  }

  async function load() {
    state = (await session((s) => s.get(KEY)))[KEY] || null;
  }

  // Keeps the progress; a failure is shown, never thrown.
  async function save() {
    try {
      await session((s) => (state ? s.set({[KEY]: state}) : s.remove(KEY)));
    } catch (error) {
      $("msg").dataset.keep = "1";
      say(stale(error) || error.message === STALE ? STALE : `進度沒能保存：${error.message}`, true);
    }
  }

  function openFile(text) {
    const file = JSON.parse(text);
    if (!FORMATS.includes(file.format)) throw new Error(`這不是 TheraNote 的 ACE 填寫檔（${FORMAT}）`);
    state = {file, status: file.cells.map((c) => (c.problems.length ? "problem" : "todo")),
      notes: file.cells.map(() => []), current: 0, picks: {}};
    state.current = nextTodo(0);
  }

  // The next cell still to go through, from index `from` on (then from the top), on or after
  // the day picked to fill from; -1 when none is left.
  function nextTodo(from) {
    const waiting = (s, i) => WAITING.includes(s) && !(state.startDay && state.file.cells[i].date < state.startDay);
    const i = state.status.findIndex((s, i) => i >= from && waiting(s, i));
    return i >= 0 ? i : state.status.findIndex(waiting);
  }

  // The file's days, Monday to Sunday: ["2026-11-09", …].
  function weekDays() {
    const [y, m, d] = state.file.week[0].split("-").map(Number);
    const last = state.file.week[1];
    const days = [];
    for (let day = new Date(Date.UTC(y, m - 1, d)); ; day.setUTCDate(day.getUTCDate() + 1)) {
      const iso = day.toISOString().slice(0, 10);
      if (iso > last || days.length >= 31) break;
      days.push(iso);
    }
    return days;
  }
  const WEEKDAYS = "日一二三四五六";
  const dayLabel = (iso) => `週${WEEKDAYS[new Date(`${iso}T12:00:00Z`).getUTCDay()]} ${monthDay(iso)}`;

  // A student's name as the key of state.picks.
  const nameKey = (cell) => `${cell.first} ${cell.last}`.toLowerCase().replace(/\s+/g, " ").trim();
  // The cell as page.js locates it: with the row the user chose for a name ACE lists twice.
  const located = (cell) => ({...cell, pick: (state.picks || {})[nameKey(cell)] ?? null});

  // "11/9" for the file's first day, to compare with ACE's "monday 11/9".
  function monthDay(iso) {
    const [, m, d] = iso.split("-").map(Number);
    return `${m}/${d}`;
  }

  // --- panel -------------------------------------------------------------------------

  const host = document.createElement("div");
  host.style.cssText = "position:fixed;top:120px;right:12px;z-index:2147483000;display:none;"; // until the toolbar button
  const root = host.attachShadow({mode: "closed"});
  root.innerHTML = `<style>
    :host{all:initial}
    .panel{width:320px;max-height:70vh;display:flex;flex-direction:column;font:13px/1.4 -apple-system,system-ui,sans-serif;
      color:#1d2327;background:#fff;border:1px solid #c7ced3;border-radius:10px;box-shadow:0 6px 24px rgba(0,0,0,.18);overflow:hidden}
    header{display:flex;align-items:center;gap:8px;padding:8px 10px;background:#0f6e72;color:#fff;font-weight:600;
      cursor:move;user-select:none;touch-action:none}
    header span{flex:1}
    header button{background:none;border:none;color:#fff;cursor:pointer;font-size:14px}
    .body{padding:10px;overflow:auto;display:flex;flex-direction:column;gap:8px}
    .msg{padding:6px 8px;border-radius:6px;background:#eef6f6;white-space:pre-line}
    .msg.error{background:#fdecea;color:#8a1c12}
    .current{border:1px solid #d7dde1;border-radius:8px;padding:8px}
    .current h3{margin:0 0 4px;font-size:14px}
    .rows{margin:4px 0;padding-left:16px}
    .rows li{margin:2px 0}
    .actions{display:flex;gap:6px;flex-wrap:wrap}
    button.act{padding:5px 10px;border-radius:6px;border:1px solid #c7ced3;background:#fff;cursor:pointer;font:inherit}
    button.primary{background:#0f6e72;border-color:#0f6e72;color:#fff}
    button:disabled{opacity:.5;cursor:default}
    ul.cells{list-style:none;margin:0;padding:0;border-top:1px solid #eee}
    ul.cells li{display:flex;gap:6px;padding:4px 2px;border-bottom:1px solid #eee;cursor:pointer}
    ul.cells li.on{background:#eef6f6}
    ul.cells li.before .who{color:#9aa1a6}
    .from{display:flex;align-items:center;gap:6px}
    .people{border-color:#e0a14a;background:#fff8ec}
    .people ul{list-style:none;margin:6px 0 0;padding:0;display:flex;flex-direction:column;gap:6px}
    .people li{display:flex;flex-direction:column;gap:4px;padding:6px;border:1px solid #ecd3ad;border-radius:6px;background:#fff}
    .from select{font:inherit;padding:2px 4px}
    ul.cells .who{flex:1}
    .badge{font-size:11px;padding:1px 6px;border-radius:9px;background:#e8eaed;white-space:nowrap}
    .badge.saved{background:#d7f0dc;color:#1b5e20}.badge.problem{background:#fdecea;color:#8a1c12}
    .badge.filling{background:#fff4ce;color:#7a5b00}
    .badge.done{background:#d7f0dc;color:#1b5e20}.badge.check,.badge.pick{background:#ffe2c2;color:#8a4500}
    .notes{margin:4px 0;padding-left:16px;color:#8a4500}
    .modal{position:fixed;inset:0;background:rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;
      font:13px/1.4 -apple-system,system-ui,sans-serif;color:#1d2327}
    .dialog{width:min(760px,94vw);max-height:86vh;display:flex;flex-direction:column;background:#fff;border-radius:10px;
      box-shadow:0 10px 40px rgba(0,0,0,.3);overflow:hidden}
    .dialog h2{margin:0;padding:10px 14px;font-size:15px;background:#8a4500;color:#fff}
    .dialog .scroll{overflow:auto;padding:10px 14px;display:flex;flex-direction:column;gap:10px}
    .dialog h4{margin:0 0 4px;font-size:13px}
    .dialog .only{font-weight:400;font-size:12px;color:#8a1c12;margin-left:6px}
    table.diff{width:100%;border-collapse:collapse;table-layout:fixed}
    table.diff th,table.diff td{border:1px solid #e3e6e8;padding:4px 6px;vertical-align:top;text-align:left;
      white-space:pre-wrap;word-break:break-word}
    table.diff th{background:#f4f6f7;font-weight:600}
    table.diff th:first-child{width:22%}
    table.diff tr.differs td{background:#fff4ce}
    table.diff tr.differs td:first-child{font-weight:600}
    table.diff td.empty{color:#9aa1a6}
    .dialog footer{display:flex;gap:8px;justify-content:flex-end;align-items:center;padding:10px 14px;border-top:1px solid #eee}
    .dialog footer .hint{flex:1;color:#5f6b73;font-size:12px}
    .hidden{display:none}
  </style>
  <div class="panel">
    <header id="drag" title="拖曳移動面板"><span>TheraNote → ACE</span><button id="close" title="關閉（點工具列的圖示再打開）">✕</button></header>
    <div class="body" id="body">
      <div class="msg" id="msg"></div>
      <div class="actions">
        <button class="act" id="pick">選擇填寫檔…</button>
        <button class="act" id="scan" title="打開 ACE 裡已經有資料的格子，和填寫檔比對（按 Cancel 關閉，不改任何資料）">掃描 ACE</button>
        <button class="act" id="clear">清除</button>
        <input type="file" id="file" accept=".json,application/json" class="hidden">
      </div>
      <label class="from hidden" id="fromRow" title="自動往下一格時，只從這一天以後的格子找；更早的格子仍可在列表點開">從
        <select id="from"></select> 開始填</label>
      <div class="current people hidden" id="people"></div>
      <div class="current hidden" id="current"></div>
      <ul class="cells" id="cells"></ul>
    </div>
  </div>
  <div class="modal hidden" id="modal"></div>`;
  const $ = (id) => root.getElementById(id);

  function say(text, error = false) {
    $("msg").textContent = text;
    $("msg").className = error ? "msg error" : "msg";
  }

  function rowText(row) {
    const parts = [row.section === "direct" ? "Direct" : row.section === "group" ? "Group" : "Indirect", row.type];
    if (row.minutes != null) parts.push(`${row.minutes} 分`);
    if (row.start) parts.push(`${row.start}–${row.end}`);
    if (row.group) parts.push(row.group_size ? `${row.group}／${row.group_size} 人` : row.group);
    return parts.join(" · ");
  }

  function render() {
    const has = Boolean(state);
    $("clear").disabled = !has || scanning;
    $("scan").disabled = !has || scanning;
    $("pick").disabled = scanning;
    $("cells").replaceChildren();
    $("current").classList.toggle("hidden", !has || state.current < 0);
    $("fromRow").classList.toggle("hidden", !has);
    if (has) {
      const days = weekDays();
      $("from").replaceChildren(...days.map((iso) => {
        const option = document.createElement("option");
        option.value = iso;
        option.textContent = dayLabel(iso);
        return option;
      }));
      $("from").value = state.startDay && days.includes(state.startDay) ? state.startDay : days[0];
      $("from").disabled = scanning;
    }
    if (!has) {
      say("在 TheraNote 按「ACE 填寫檔」存一週的檔案，再到這裡選擇它。");
      return;
    }
    state.file.cells.forEach((cell, i) => {
      const li = document.createElement("li");
      li.className = [i === state.current ? "on" : "",
        state.startDay && cell.date < state.startDay ? "before" : ""].join(" ").trim();
      const who = document.createElement("span");
      who.className = "who";
      who.textContent = `${monthDay(cell.date)} ${cell.first} ${cell.last}`;
      const badge = document.createElement("span");
      badge.className = `badge ${state.status[i]}`;
      badge.textContent = STATUS[state.status[i]];
      li.append(who, badge);
      li.addEventListener("click", () => showCell(i));
      $("cells").append(li);
    });
    if (state.current >= 0) renderCurrent(state.file.cells[state.current], state.status[state.current]);
    const left = state.status.filter((s, i) => WAITING.includes(s)
      && !(state.startDay && state.file.cells[i].date < state.startDay)).length;
    if (!$("msg").dataset.keep) say(left ? `還有 ${left} 格待填。` : "全部處理完了。填完請刪除下載的填寫檔。");
    delete $("msg").dataset.keep;
  }

  function renderCurrent(cell, status) {
    const box = $("current");
    box.replaceChildren();
    const title = document.createElement("h3");
    title.textContent = `${cell.first} ${cell.last} · ${cell.date}`;
    const list = document.createElement("ul");
    list.className = "rows";
    for (const row of cell.rows) {
      const li = document.createElement("li");
      li.textContent = rowText(row);
      list.append(li);
    }
    box.append(title, list);
    const notes = (state.notes && state.notes[state.current]) || [];
    if (status === "check" && notes.length) {
      const head = document.createElement("div");
      head.textContent = "ACE 已經有資料，但和檔案不同：";
      const diff = document.createElement("ul");
      diff.className = "notes";
      for (const note of notes) {
        const li = document.createElement("li");
        li.textContent = note;
        diff.append(li);
      }
      box.append(head, diff);
    }
    for (const p of cell.problems) {
      const note = document.createElement("div");
      note.className = "msg error";
      note.textContent = PROBLEMS[p] || p;
      box.append(note);
    }
    const actions = document.createElement("div");
    actions.className = "actions";
    const fill = button("填這一格", "primary", () => fillCurrent());
    fill.disabled = scanning || status === "filling" || cell.problems.length > 0;
    const skip = button(status === "skipped" ? "改回待填" : "跳過", "", () => {
      const i = state.current;
      state.status[i] = status === "skipped" ? "todo" : "skipped";
      if (status === "skipped") { save(); render(); return; }
      advance(i, "已跳過這一格。");
    });
    skip.disabled = scanning || status === "filling";
    actions.append(fill, skip);
    box.append(actions);
  }

  // Asks, in a dialog over the page, whether to replace what ACE has with TheraNote's rows,
  // showing both side by side with what differs marked; resolves with "replace" or "keep".
  function chooseReplace(cell, count, pairs) {
    return new Promise((resolve) => {
      const modal = $("modal");
      const el = (tag, text, cls) => {
        const e = document.createElement(tag);
        if (text != null) e.textContent = text;
        if (cls) e.className = cls;
        return e;
      };
      const dialog = el("div", null, "dialog");
      const differ = pairs.some((p) => p.only || p.fields.some((f) => f.differs));
      const scroll = el("div", null, "scroll");
      scroll.append(el("div", `${cell.first} ${cell.last} ${monthDay(cell.date)}：ACE 這一格已經有 ${count} 筆資料。`
        + (differ ? "黃底是 ACE 現在的內容和準備填入的 TheraNote 資料不同的地方。"
          : "內容和準備填入的 TheraNote 資料相同。")));
      for (const pair of pairs) {
        const block = el("div");
        const head = el("h4", pair.label);
        if (pair.only) {
          head.append(el("span", pair.only === "ace" ? "只有 ACE 有：取代後會刪除" : "ACE 沒有：取代後會新增", "only"));
        }
        const table = el("table", null, "diff");
        const top = el("tr");
        top.append(el("th", "欄位"), el("th", "ACE 現在"), el("th", "TheraNote（準備填入）"));
        table.append(top);
        for (const f of pair.fields) {
          const tr = el("tr", null, f.differs ? "differs" : "");
          tr.append(el("td", f.name), el("td", f.ace || "（空白）", f.ace ? "" : "empty"),
            el("td", f.file || "（空白）", f.file ? "" : "empty"));
          table.append(tr);
        }
        block.append(head, table);
        scroll.append(block);
      }
      const done = (key) => {
        modal.replaceChildren();
        modal.classList.add("hidden");
        resolve(key);
      };
      const foot = el("footer");
      foot.append(el("span", "取代後仍要在 ACE 視窗按 Save Changes 才會存。", "hint"),
        button("保留 ACE 原本的資料", "", () => done("keep")),
        button("取代成 TheraNote 的資料", "primary", () => done("replace")));
      dialog.append(el("h2", "這一格 ACE 已經有資料"), scroll, foot);
      modal.replaceChildren(dialog);
      modal.classList.remove("hidden");
    });
  }

  function button(text, kind, onClick) {
    const b = document.createElement("button");
    b.className = `act ${kind}`;
    b.textContent = text;
    b.addEventListener("click", onClick);
    return b;
  }

  // --- filling -----------------------------------------------------------------------

  // The grid cell of `cell` in ACE, or an error saying why it cannot be found.
  async function findCell(cell) {
    const week = await ask("week");
    if (!week.length || !week[0].endsWith(` ${monthDay(state.file.week[0])}`)) {
      throw new Error(`ACE 現在顯示的週（${week[0] || "?"}）不是檔案的週（${state.file.week[0]} 起），請先切換週次。`);
    }
    let spot = await ask("locate", located(cell));
    if (spot.matches > 1) {
      rememberPick(cell, await choosePerson(cell, spot));
      spot = await ask("locate", located(cell));
    }
    if (spot.matches !== 1) {
      throw new Error(spot.matches ? `ACE 清單有 ${spot.matches} 位 ${cell.first} ${cell.last}，請手動填。`
        : spot.partial ? `ACE 清單這一頁找不到 ${cell.first} ${cell.last}，請翻到這位學生所在的那一頁再按一次。`
        : `ACE 清單找不到 ${cell.first} ${cell.last}（可能被篩選掉，或 ACE 上的名字拼法不同），請手動填。`);
    }
    return spot;
  }

  // Keeps which ACE row is the cell's student (for this file); the other cells waiting on the
  // same choice can be gone through now.
  function rememberPick(cell, pick) {
    state.picks = {...(state.picks || {}), [nameKey(cell)]: pick};
    state.file.cells.forEach((c, i) => {
      if (state.status[i] === "pick" && nameKey(c) === nameKey(cell)) state.status[i] = "todo";
    });
    save();
  }

  // ACE lists several students of the cell's name: shows them in the panel, each with the text
  // of its row, to be opened in ACE for checking and then chosen. Resolves with which of them
  // (in grid order) was chosen; the choice holds for this file only (see state.picks).
  // Rejects when the user leaves the choice for later.
  function choosePerson(cell, spot) {
    return new Promise((resolve, reject) => {
      const box = $("people");
      const finish = async (pick) => {
        await ask("cancel").catch(() => {}); // a window opened for checking
        box.replaceChildren();
        box.classList.add("hidden");
        if (pick === null) reject(new Error(`還沒選擇是哪一位 ${cell.first} ${cell.last}，這一格先不處理。`));
        else resolve(pick);
      };
      const head = document.createElement("div");
      head.textContent = `ACE 清單有 ${spot.candidates.length} 位 ${cell.first} ${cell.last}。`
        + "請按「在 ACE 打開檢查」看是哪一位（看完按 Cancel），再按「就是這位」。"
        + "這次載入的填寫檔，這個名字都會用你選的那一列；載入別週的檔案時會再請你選一次。";
      const list = document.createElement("ul");
      spot.candidates.forEach((candidate, pick) => {
        const li = document.createElement("li");
        const text = document.createElement("span");
        text.textContent = candidate.text;
        const actions = document.createElement("div");
        actions.className = "actions";
        actions.append(
          button("在 ACE 打開檢查", "", async () => {
            try {
              await ask("cancel").catch(() => {});
              await ask("open", {row: candidate.row, col: spot.col, watch: true});
            } catch (error) {
              $("msg").dataset.keep = "1";
              say(error.message, true);
            }
          }),
          button("就是這位", "primary", () => finish(pick)));
        li.append(text, actions);
        list.append(li);
      });
      const later = button("先不選", "", () => finish(null));
      box.replaceChildren(head, list, later);
      box.classList.remove("hidden");
      $("msg").dataset.keep = "1";
      say(`${cell.first} ${cell.last} 在 ACE 有同名的學生，請先在下方選擇是哪一位。`);
    });
  }

  // The cell whose ACE window the panel opened for looking at (not filling), or -1.
  let shown = -1;
  let shownSpot = null;

  // Closes, with Cancel, the window opened by showCell, so another can be opened.
  async function closeShown() {
    if (shown < 0) return;
    shown = -1;
    await ask("cancel");
  }

  // Picks a cell from the list and opens its ACE window for the user to look at, so they need
  // not find it in the grid; nothing is filled in. Not while a cell is being filled or scanned.
  async function showCell(i, lead = "") {
    if (scanning || state.status.includes("filling")) {
      state.current = i; save(); render();
      return;
    }
    state.current = i;
    save(); render();
    const cell = state.file.cells[i];
    try {
      await closeShown();
      const spot = await findCell(cell);
      await ask("open", {...spot, watch: true});
      shown = i;
      shownSpot = spot;
      $("msg").dataset.keep = "1";
      say(`${lead}已在 ACE 打開 ${cell.first} ${cell.last} ${monthDay(cell.date)}。看完按 Cancel 關閉；`
        + "要用 TheraNote 的資料填，按「填這一格」。");
    } catch (error) {
      $("msg").dataset.keep = "1";
      say(`${lead}${error.message}`, true);
    }
    render();
  }

  // After a cell is done with (filled, saved, cancelled or skipped): the next cell still to go
  // through is picked and its ACE window opened, so the user need not look for it.
  function advance(from, lead) {
    state.current = nextTodo(from + 1);
    save();
    if (state.current < 0) {
      $("msg").dataset.keep = "1";
      say(`${lead}全部處理完了。填完請刪除下載的填寫檔。`);
      render();
      return;
    }
    showCell(state.current, `${lead}\n`);
  }

  async function fillCurrent() {
    const i = state.current;
    const cell = state.file.cells[i];
    try {
      // The window already opened for looking at this cell is used as it is.
      let spot = null, existing = null;
      if (shown === i) {
        spot = shownSpot;
        shown = -1;
        existing = await ask("adopt").catch(() => null);
      }
      if (!existing) {
        await closeShown();
        spot = await findCell(cell);
      }
      const billsMa = cell.rows.some((r) => r.type === "MA ACCESS Billing");
      const maNote = spot.maAccess !== null && spot.maAccess !== billsMa && cell.rows.length
        ? `注意：ACE 的 MA Access 是「${spot.maAccess ? "Yes" : "No"}」，和 TheraNote 的 MA billing 設定不同。` : "";
      state.status[i] = "filling";
      render();
      if (!existing) existing = await ask("open", spot);
      const count = existing.direct + existing.group + existing.indirect;
      if (count) {
        const pairs = await ask("diff", {rows: cell.rows});
        $("msg").dataset.keep = "1";
        say("ACE 這一格已經有資料：請在對話框選擇取代或保留。");
        const choice = await chooseReplace(cell, count, pairs);
        if (choice === "keep") {
          await ask("cancel");
          state.status[i] = "skipped";
          advance(i, "已保留 ACE 原本的資料（這一格標記為跳過）。");
          return;
        }
        await ask("clear");
      }
      save();
      const notes = await ask("fill", {rows: cell.rows});
      $("msg").dataset.keep = "1";
      say(["已填好。請在 ACE 視窗檢查，沒問題就按 Save Changes；按 Cancel 會標記為跳過。", maNote, ...notes]
        .filter(Boolean).join("\n"));
      render();
    } catch (error) {
      if (state.status[i] === "filling") state.status[i] = "todo";
      $("msg").dataset.keep = "1";
      say(error.message, true);
      save(); render();
    }
  }

  // Right after a file is loaded, and again on the 掃描 ACE button. Each cell ACE already has entries in is opened, compared with
  // the file and closed again with Cancel. The same entries mark it done, other entries mark it
  // for checking (with what differs), and an empty cell stays as it was.
  async function scanAll() {
    if (!state || scanning) return;
    scanning = true;
    await closeShown().catch(() => {});
    let done = 0, check = 0, pick = 0, stopped = "";
    const later = new Set(); // the names the user left to choose later
    try {
      const week = await ask("week");
      if (!week.length || !week[0].endsWith(` ${monthDay(state.file.week[0])}`)) {
        throw new Error(`ACE 現在顯示的週（${week[0] || "?"}）不是檔案的週（${state.file.week[0]} 起），請先切換週次再按「掃描 ACE」。`);
      }
      const cells = state.file.cells;
      for (let i = 0; i < cells.length; i++) {
        if (!["todo", "check", "pick", "problem", "skipped"].includes(state.status[i])) continue;
        say(`掃描 ACE 已有的資料… ${i + 1}／${cells.length}`);
        try {
          let result = await ask("scan", located(cells[i]));
          // A name ACE lists twice: the scan waits for the user to say which student it is,
          // then checks this cell again with that one before going on.
          if (result.state === "unknown" && result.matches > 1 && state.status[i] !== "problem"
              && !later.has(nameKey(cells[i]))) {
            const chosen = await choosePerson(cells[i], result).catch(() => null);
            if (chosen === null) {
              later.add(nameKey(cells[i])); // not asked again in this scan
            } else {
              rememberPick(cells[i], chosen);
              say(`重新檢查 ${cells[i].first} ${cells[i].last} ${monthDay(cells[i].date)}… ${i + 1}／${cells.length}`);
              result = await ask("scan", located(cells[i]));
            }
          }
          if (result.state === "unknown" && result.matches > 1 && state.status[i] !== "problem") {
            state.status[i] = "pick"; state.notes[i] = []; pick++;
          } else if (result.state === "same") { state.status[i] = "done"; state.notes[i] = []; done++; }
          else if (result.state === "different" && state.status[i] !== "problem") {
            state.status[i] = "check"; state.notes[i] = result.notes; check++;
          }
        } catch (error) {
          // Stop here rather than click on behind a window left open; say why.
          await ask("cancel").catch(() => {});
          stopped = `掃描在第 ${i + 1} 格（${cells[i].first} ${cells[i].last} ${monthDay(cells[i].date)}）停下：${error.message}`;
          break;
        }
      }
      state.current = nextTodo(0);
      $("msg").dataset.keep = "1";
      const left = state.status.filter((s) => s === "todo").length;
      say(`${stopped ? "掃描未完成" : "掃描完成"}：${done} 格已經填過且和 TheraNote 一致（已完成），${left} 格還沒填（待填）。`
        + (check ? `\n⚠ ${check} 格 ACE 已經有資料但和 TheraNote 不同（需確認）：輪到那一格時會讓你選擇要覆蓋或保留。` : "")
        + (pick ? `\n⚠ ${pick} 格的學生在 ACE 有同名的兩位以上（需選人）：輪到那一格時請選擇是哪一位，選好後這個名字都用那一位。` : "")
        + (stopped ? `\n${stopped}\n其餘的格子照原本的狀態，處理好後可以再按「掃描 ACE」。` : ""), Boolean(stopped));
    } catch (error) {
      $("msg").dataset.keep = "1";
      say(error.message, true);
    } finally {
      scanning = false;
      save(); render();
    }
    // The next cell's student is listed twice in ACE: ask which one now.
    if (state && state.current >= 0 && state.status[state.current] === "pick") {
      showCell(state.current, `${$("msg").textContent}\n\n`);
    }
  }

  function windowClosed(saved, viewed) {
    if (!state) return;
    shown = -1;
    if (viewed) return; // a window opened only to look at
    const i = state.status.indexOf("filling");
    if (i < 0) return;
    state.status[i] = saved ? "saved" : "skipped";
    advance(i, saved ? "已存。" : "視窗關閉但沒有看到「Time entries saved.」，這格標記為跳過。");
  }

  // --- wiring ------------------------------------------------------------------------

  $("pick").addEventListener("click", () => $("file").click());
  $("file").addEventListener("change", async () => {
    const f = $("file").files[0];
    $("file").value = "";
    if (!f) return;
    try {
      openFile(await f.text());
      await save();
      $("msg").dataset.keep = "1";
      say(`已載入 ${state.file.cells.length} 格，先掃描 ACE 已有的資料…`);
      render();
      await scanAll(); // which cells are filled already, and which differ from the file
    } catch (error) {
      say(error.message, true);
    }
  });
  $("scan").addEventListener("click", () => scanAll());
  $("from").addEventListener("change", () => {
    if (!state || scanning) return;
    state.startDay = $("from").value;
    const i = nextTodo(0);
    if (i < 0) {
      state.current = i;
      save();
      $("msg").dataset.keep = "1";
      say(`${dayLabel(state.startDay)} 以後沒有待填的格子了。`);
      render();
      return;
    }
    showCell(i, `從 ${dayLabel(state.startDay)} 開始。\n`);
  });
  $("clear").addEventListener("click", async () => {
    if (!confirm("清除載入的填寫檔和進度？（ACE 裡已存的資料不受影響）")) return;
    state = null;
    await save();
    render();
  });
  const show = (on) => { host.style.display = on ? "block" : "none"; if (on) keepInView(); };

  // The panel is moved by its header and stays where it was left (per browser, in
  // chrome.storage.local), always kept within the window.
  const POSITION = "theranoteAcePosition";
  function place(left, top) {
    const width = host.offsetWidth || 320, height = host.offsetHeight || 60;
    left = Math.min(Math.max(0, left), Math.max(0, window.innerWidth - width));
    top = Math.min(Math.max(0, top), Math.max(0, window.innerHeight - Math.min(height, 40)));
    Object.assign(host.style, {left: `${left}px`, top: `${top}px`, right: "auto"});
    return {left, top};
  }
  function keepInView() {
    if (host.style.left) place(parseFloat(host.style.left), parseFloat(host.style.top));
  }
  let dragging = null;
  $("drag").addEventListener("pointerdown", (event) => {
    if (event.button !== 0 || event.target.closest("button")) return;
    const box = host.getBoundingClientRect();
    dragging = {dx: event.clientX - box.left, dy: event.clientY - box.top};
    $("drag").setPointerCapture(event.pointerId);
    event.preventDefault();
  });
  $("drag").addEventListener("pointermove", (event) => {
    if (dragging) place(event.clientX - dragging.dx, event.clientY - dragging.dy);
  });
  const drop = () => {
    if (!dragging) return;
    dragging = null;
    chrome.storage.local.set({[POSITION]: {left: parseFloat(host.style.left), top: parseFloat(host.style.top)}})
      .catch(() => {}); // only the remembered position is lost
  };
  $("drag").addEventListener("pointerup", drop);
  $("drag").addEventListener("pointercancel", drop);
  window.addEventListener("resize", keepInView);
  chrome.storage.local.get(POSITION).then((saved) => {
    if (saved[POSITION]) place(saved[POSITION].left, saved[POSITION].top);
  }).catch(() => {});
  $("close").addEventListener("click", () => show(false));
  chrome.runtime.onMessage.addListener((msg) => {
    if (msg && msg.theranoteAce === "toggle") show(host.style.display === "none");
  });

  document.documentElement.append(host);
  load().then(() => {
    if (state) {
      state.status = state.status.map((s) => (s === "filling" ? "todo" : s)); // reloaded mid-fill
      state.notes = state.notes || state.file.cells.map(() => []);
      state.picks = state.picks || {};
    }
    render();
  }, (error) => {
    render();
    $("msg").dataset.keep = "1";
    say(stale(error) || error.message === STALE ? STALE : `讀不到先前的進度（${error.message}），請重新選擇填寫檔。`, true);
  });
})();
