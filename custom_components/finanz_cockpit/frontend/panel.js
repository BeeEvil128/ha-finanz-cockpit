/* Finanz-Cockpit – the page in the sidebar. No dependencies, no build step. */
const DOMAIN = "finanz_cockpit";

const TEXT = {
  de: {
    title: "Finanzen", overview: "Übersicht", bookings: "Umsätze", receipts: "Belege", plan: "Planung",
    free: "Frei diesen Monat", freeSub: "Einnahmen minus feste Kosten, Rücklagen und Budgets",
    income: "Einnahmen", fixed: "Feste Kosten", reserve: "Rücklagen", budgets: "Budgets", loose: "Nicht zugeordnet",
    reserveInfo: "Seltene Rechnungen, auf Monate verteilt", accounts: "Konten", total: "Zusammen",
    due: "Fällig in 14 Tagen", noneDue: "In den nächsten 14 Tagen ist nichts offen.", paid: "Bezahlt", overdue: "überfällig",
    spentOf: (a, b) => `${a} von ${b}`, left: (a) => `noch ${a}`, over: (a) => `${a} drüber`, noLimit: "Kein Betrag geplant",
    history: "Ausgaben je Monat", historySub: "Budgets und nicht Zugeordnetes, ohne feste Kosten",
    scan: "Kassenbon scannen", camera: "Foto aufnehmen", file: "Datei wählen", addPage: "Weitere Seite", read: "Bon auslesen",
    reading: "Die KI liest den Bon …", readingSub: "Das dauert meist 10 bis 30 Sekunden.", pages: (n) => (n === 1 ? "1 Seite bereit" : `${n} Seiten bereit`),
    scanHint: "Den ganzen Bon flach und bei gutem Licht fotografieren. Lange Bons in mehreren Fotos.",
    duplicate: "Diesen Bon gab es schon, er wurde nicht doppelt gezählt.", scanned: "Bon gespeichert",
    sync: "Umsätze abrufen", syncing: "Wird abgerufen …", synced: (n) => (n === 1 ? "1 neuer Umsatz" : `${n} neue Umsätze`),
    lastSync: (d) => `Zuletzt abgerufen: ${d}`, never: "Noch nie abgerufen", openOnly: "Offen", all: "Alle",
    noOpen: "Alles zugeordnet.", noBookings: "Noch keine Umsätze.", assign: "Wofür war das?", learn: "Diesen Händler künftig immer so zuordnen",
    ignore: "Nicht mitzählen", transfer: "Eigene Umbuchung", reset: "Zuordnung aufheben", asFixed: "Als feste Kosten anlegen",
    asIncome: "Als Einnahme anlegen", withReceipt: "Bon", ignored: "Zählt nicht mit", transferTag: "Umbuchung", incomeTag: "Eingang",
    found: "Regelmäßige Zahlungen gefunden", foundSub: "Mit einem Tipp in die Planung übernehmen", take: "Übernehmen", dismiss: "Nein",
    monthsSeen: (n) => `in ${n} Monaten gesehen`, noReceipts: "Noch keine Belege. Der erste Bon ist in einer Minute drin.",
    addReceipt: "Von Hand eintragen", linked: "Zahlung gefunden", rest: "Differenz zum Endbetrag", unassigned: "Ohne Budget",
    dateGuessed: "Datum prüfen", showPhoto: "Foto ansehen", page: (n) => `Seite ${n}`, positions: "Positionen", addLine: "Position hinzufügen",
    store: "Geschäft", date: "Datum", amount: "Betrag", name: "Name", save: "Speichern", cancel: "Abbrechen", del: "Löschen",
    delAsk: "Wirklich löschen?", close: "Schließen", add: "Hinzufügen", addFixed: "Feste Kosten", addIncome: "Einnahme", addBudget: "Budget",
    rhythm: "Rhythmus", monthly: "monatlich", quarterly: "vierteljährlich", halfyearly: "halbjährlich", yearly: "jährlich",
    day: "Tag im Monat", firstMonth: "Fällig zum ersten Mal im", match: "Woran erkennt man die Zahlung?",
    matchHint: "Empfänger oder Text auf dem Kontoauszug, mehrere mit Komma. Leer = Name.", hint: "Was gehört hinein?",
    hintHint: "Hilft der KI beim Zuordnen.", perMonth: "je Monat", perYear: "im Jahr", icon: "Symbol", color: "Farbe",
    noFixed: "Noch keine festen Kosten. Trage Miete, Strom und Versicherungen ein.", noIncome: "Noch keine Einnahmen.",
    lastPaid: (d) => `bezahlt für ${d}`, start: "Erste Schritte", stepBank: "Bankkonto verbinden", stepAi: "KI für Kassenbons wählen",
    stepIncome: "Einnahmen eintragen", stepFixed: "Feste Kosten eintragen", stepBudgets: "Budgets festlegen",
    stale: "Stand veraltet", consent: (n) => `Zugang läuft in ${n} Tagen ab`, bankError: "Abruf fehlgeschlagen", noValue: "Kein Wert",
    noAccounts: "Noch kein Konto ausgewählt.", settings: "Einstellungen", loading: "Lädt …", failed: "Das hat nicht geklappt.",
    denied: "Diese Seite ist nur für Administratoren freigegeben.", menu: "Menü", tooBig: "Die Datei ist zu groß (höchstens 12 MB).",
    aiMissing: "Zum Auslesen fehlt noch eine KI. Bis dahin kannst du Belege von Hand eintragen.", undo: "Rückgängig",
  },
  en: {
    title: "Finances", overview: "Overview", bookings: "Payments", receipts: "Receipts", plan: "Plan",
    free: "Free this month", freeSub: "Income minus fixed costs, reserves and budgets",
    income: "Income", fixed: "Fixed costs", reserve: "Reserves", budgets: "Budgets", loose: "Unassigned",
    reserveInfo: "Rare bills, spread over the months", accounts: "Accounts", total: "Together",
    due: "Due in 14 days", noneDue: "Nothing is due in the next 14 days.", paid: "Paid", overdue: "overdue",
    spentOf: (a, b) => `${a} of ${b}`, left: (a) => `${a} left`, over: (a) => `${a} over`, noLimit: "No amount planned",
    history: "Spending per month", historySub: "Budgets and unassigned payments, without fixed costs",
    scan: "Scan receipt", camera: "Take photo", file: "Choose file", addPage: "Another page", read: "Read receipt",
    reading: "The AI is reading the receipt …", readingSub: "This usually takes 10 to 30 seconds.", pages: (n) => (n === 1 ? "1 page ready" : `${n} pages ready`),
    scanHint: "Lay the whole receipt flat and use good light. Take several photos of long receipts.",
    duplicate: "This receipt was already there, it was not counted twice.", scanned: "Receipt saved",
    sync: "Fetch payments", syncing: "Fetching …", synced: (n) => (n === 1 ? "1 new payment" : `${n} new payments`),
    lastSync: (d) => `Last fetched: ${d}`, never: "Never fetched", openOnly: "Open", all: "All",
    noOpen: "Everything is assigned.", noBookings: "No payments yet.", assign: "What was this for?", learn: "Always assign this merchant like this",
    ignore: "Do not count", transfer: "Own transfer", reset: "Remove assignment", asFixed: "Add as fixed cost",
    asIncome: "Add as income", withReceipt: "Receipt", ignored: "Not counted", transferTag: "Transfer", incomeTag: "Incoming",
    found: "Regular payments found", foundSub: "Add them to your plan with one tap", take: "Add", dismiss: "No",
    monthsSeen: (n) => `seen in ${n} months`, noReceipts: "No receipts yet. The first one takes a minute.",
    addReceipt: "Enter by hand", linked: "Payment found", rest: "Difference to the total", unassigned: "No budget",
    dateGuessed: "Check date", showPhoto: "Show photo", page: (n) => `Page ${n}`, positions: "Items", addLine: "Add item",
    store: "Store", date: "Date", amount: "Amount", name: "Name", save: "Save", cancel: "Cancel", del: "Delete",
    delAsk: "Really delete?", close: "Close", add: "Add", addFixed: "Fixed cost", addIncome: "Income", addBudget: "Budget",
    rhythm: "Rhythm", monthly: "monthly", quarterly: "quarterly", halfyearly: "half-yearly", yearly: "yearly",
    day: "Day of month", firstMonth: "First due in", match: "How to recognise the payment?",
    matchHint: "Payee or text on the bank statement, several with commas. Empty = name.", hint: "What belongs in it?",
    hintHint: "Helps the AI to assign.", perMonth: "per month", perYear: "per year", icon: "Icon", color: "Color",
    noFixed: "No fixed costs yet. Add rent, electricity and insurance.", noIncome: "No income yet.",
    lastPaid: (d) => `paid for ${d}`, start: "First steps", stepBank: "Connect a bank account", stepAi: "Choose an AI for receipts",
    stepIncome: "Add your income", stepFixed: "Add fixed costs", stepBudgets: "Set your budgets",
    stale: "Outdated", consent: (n) => `Access expires in ${n} days`, bankError: "Fetching failed", noValue: "No value",
    noAccounts: "No account selected yet.", settings: "Settings", loading: "Loading …", failed: "That did not work.",
    denied: "Only administrators may see this page.", menu: "Menu", tooBig: "The file is too large (12 MB at most).",
    aiMissing: "Reading needs an AI, which is not selected yet. You can enter receipts by hand.", undo: "Undo",
  },
};

const ICONS = ["mdi:cart", "mdi:bottle-tonic-plus", "mdi:gas-station", "mdi:food", "mdi:hammer-wrench", "mdi:tshirt-crew",
  "mdi:medical-bag", "mdi:party-popper", "mdi:paw", "mdi:baby-carriage", "mdi:school", "mdi:car", "mdi:gift", "mdi:airplane",
  "mdi:flower", "mdi:book-open-variant", "mdi:dumbbell", "mdi:dots-horizontal-circle"];
const COLORS = ["#34d399", "#22d3ee", "#38bdf8", "#818cf8", "#a78bfa", "#f472b6", "#fb7185", "#fb923c", "#fbbf24", "#94a3b8"];

const esc = (value) => String(value ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

const CSS = `
:host{display:block;color-scheme:dark;--glass:rgba(255,255,255,.055);--line:rgba(255,255,255,.11);--tx:#eef2ff;--mu:#a3afcd;--ok:#34d399;--warn:#fbbf24;--bad:#fb7185;--ac:#38bdf8;
  color:var(--tx);font:16px/1.4 var(--ha-font-family-body,Inter,system-ui,sans-serif)}
*{box-sizing:border-box}
[hidden]{display:none!important}
.root{min-height:100vh;min-height:100dvh;
  background:radial-gradient(1200px 600px at 10% -10%,#1d3a8a55,transparent 60%),radial-gradient(900px 500px at 100% 0,#7c3aed40,transparent 55%),linear-gradient(160deg,#0a1020,#101b35)}
.wrap{max-width:1180px;margin:0 auto;padding:16px 18px 110px}
button,input,select{font:inherit;color:inherit}
button{cursor:pointer;background:none;border:0}
:focus-visible{outline:2px solid #7dd3fc;outline-offset:2px}
ha-icon{--mdc-icon-size:22px;flex:none}
.top{display:flex;align-items:center;gap:10px;margin-bottom:18px}
.top h1{margin:0;font-size:1.5rem;font-weight:800;letter-spacing:-.02em;flex:1}
.sq{width:46px;height:46px;border-radius:15px;border:1px solid var(--line);background:var(--glass);display:grid;place-items:center}
.sq.cam{border-color:#38bdf866;background:#38bdf81f;color:#7dd3fc}
nav{display:flex;gap:4px;padding:5px;border:1px solid var(--line);border-radius:18px;background:#111b34}
nav button{display:flex;align-items:center;justify-content:center;gap:8px;padding:10px 16px;border-radius:14px;color:var(--mu);font-weight:600;font-size:.92rem;position:relative}
nav button[aria-current=page]{background:#38bdf826;color:#e0f2fe}
nav em{font-style:normal;font-size:.7rem;font-weight:700;background:var(--warn);color:#0b1020;border-radius:99px;padding:1px 7px}
.card{background:var(--glass);border:1px solid var(--line);border-radius:22px;padding:20px;box-shadow:0 12px 40px -18px #000a}
.sec{margin:30px 0 12px;display:flex;align-items:center;justify-content:space-between;gap:10px 14px;flex-wrap:wrap}
.sec h2{margin:0;font-size:1.2rem;font-weight:700;display:flex;gap:10px;align-items:center}
.sec small,.sub{color:var(--mu);font-size:.85rem}
.hero{display:grid;grid-template-columns:minmax(230px,320px) 1fr;gap:28px;align-items:center;padding:26px}
.k{color:var(--mu);font-size:.9rem;font-weight:600}
.big{font-size:clamp(2.2rem,8vw,3.4rem);font-weight:800;letter-spacing:-.03em;line-height:1.1;margin:6px 0 8px;font-variant-numeric:tabular-nums}
.neg{color:var(--bad)}.pos{color:var(--ok)}
.wf{display:grid;gap:11px}
.wr{display:grid;grid-template-columns:130px 1fr 104px;gap:12px;align-items:center;font-size:.9rem}
.wr b{text-align:right;font-variant-numeric:tabular-nums}
.bar{height:12px;border-radius:99px;background:rgba(255,255,255,.07);overflow:hidden;position:relative}
.bar i{position:absolute;inset:0 auto 0 0;border-radius:99px;transition:width .5s}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));gap:12px}
.tile{padding:15px 16px;border-radius:18px;display:flex;flex-direction:column;gap:8px;text-align:left;width:100%;background:var(--glass);border:1px solid var(--line);min-width:0}
button.tile:hover,button.row:hover{background:rgba(255,255,255,.09)}
.tile .t{display:flex;align-items:center;gap:10px;min-width:0}
.tile .t span,.grow{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tile .v{font-size:1.4rem;font-weight:750;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.pi{width:40px;height:40px;border-radius:13px;display:grid;place-items:center;background:color-mix(in srgb,var(--c) 22%,transparent);color:var(--c);flex:none}
.chip{display:inline-flex;align-items:center;gap:5px;padding:2px 10px;border-radius:99px;font-size:.76rem;font-weight:600;border:1px solid var(--line);background:rgba(255,255,255,.05);color:var(--mu);white-space:nowrap;max-width:100%;overflow:hidden;text-overflow:ellipsis}
.chip.ok{color:var(--ok);border-color:#34d39955;background:#34d3991a}.chip.warn{color:var(--warn);border-color:#fbbf2455;background:#fbbf241a}.chip.bad{color:var(--bad);border-color:#fb718555;background:#fb71851a}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.list{display:grid;gap:7px}
.row{display:flex;align-items:center;gap:12px;width:100%;text-align:left;padding:11px 14px;border-radius:15px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.07);min-height:58px}
.row .mid{flex:1;min-width:0}.row .mid b{display:block;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.row .mid small{color:var(--mu);display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.row .amt{font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}
.row .dt{color:var(--mu);font-size:.85rem;width:46px;flex:none;font-variant-numeric:tabular-nums}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:8px 18px;border-radius:14px;font-weight:650;border:1px solid var(--line);background:rgba(255,255,255,.07)}
.btn.pri{background:var(--ac);border-color:var(--ac);color:#06202e}.btn.dan{color:var(--bad);border-color:#fb718555}
.btn.sm{min-height:38px;padding:5px 13px;font-size:.86rem}.btn:disabled{opacity:.55;cursor:default}
.btns{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.empty{color:var(--mu);padding:18px;text-align:center;border:1px dashed var(--line);border-radius:18px}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:9px;margin-top:12px}
.step{display:flex;gap:10px;align-items:center;padding:11px 13px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid var(--line);text-align:left;font-size:.92rem;font-weight:600}
.step.done{color:var(--mu);font-weight:400}.step.done ha-icon{color:var(--ok)}
.hist{display:grid;grid-template-columns:repeat(6,1fr);gap:10px;height:190px}
.hist div{display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px;font-size:.78rem;color:var(--mu);min-width:0;height:100%}
.hist i{width:100%;max-width:58px;border-radius:9px 9px 4px 4px;background:#38bdf866;min-height:3px}
.hist div:last-child i{background:var(--ac)}.hist b{color:var(--tx);font-variant-numeric:tabular-nums}
.two{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:start}
.two .sec{margin-top:26px}
dialog{border:1px solid var(--line);border-radius:24px;background:#131e3a;color:var(--tx);padding:0;width:min(620px,calc(100vw - 24px));max-height:calc(100dvh - 40px);box-shadow:0 30px 90px #000c}
dialog::backdrop{background:#050914c9}
dialog form,dialog .in{padding:22px;display:grid;gap:16px}
dialog h3{margin:0;font-size:1.25rem;display:flex;align-items:center;gap:10px}
dialog h3 span{flex:1;min-width:0}
label.f{display:grid;gap:6px;font-size:.88rem;color:var(--mu);font-weight:600;min-width:0}
label.f small{font-weight:400}
input:not([type=checkbox]):not([type=radio]):not([type=file]),select{width:100%;min-height:46px;padding:9px 12px;border-radius:13px;border:1px solid var(--line);background:#0c1530;color:var(--tx);font-size:1rem;min-width:0}
.fg{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.ck{display:flex;gap:12px;align-items:center;font-size:.95rem;min-height:44px}.ck input{width:22px;height:22px;accent-color:var(--ac);flex:none}
.pick{display:grid;grid-template-columns:repeat(auto-fill,minmax(165px,1fr));gap:8px}
.pick button{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:14px;border:1px solid var(--line);background:rgba(255,255,255,.04);text-align:left;font-weight:600;font-size:.9rem;min-width:0;min-height:56px}
.pick button:hover{background:rgba(255,255,255,.1)}.pick span{min-width:0;overflow-wrap:anywhere}
.opts{display:flex;flex-wrap:wrap;gap:8px}.opts label{position:relative}
.opts input{position:absolute;opacity:0;inset:0;width:100%;height:100%;cursor:pointer;margin:0}
.opts span{width:44px;height:44px;border-radius:13px;display:grid;place-items:center;border:2px solid transparent;background:rgba(255,255,255,.06)}
.opts input:checked+span{border-color:#fff}.opts input:focus-visible+span{outline:2px solid #7dd3fc;outline-offset:2px}
.li{display:grid;grid-template-columns:1fr 96px 44px;gap:8px;padding-bottom:12px;border-bottom:1px solid rgba(255,255,255,.08)}
.li select{grid-column:1/3}
.scan{display:grid;gap:14px;justify-items:center;text-align:center;padding:12px 0}.card.scan{padding:22px}
.scan .ring{width:92px;height:92px;border-radius:50%;display:grid;place-items:center;background:#38bdf81f;color:#7dd3fc;border:1px solid #38bdf866}
.scan .ring ha-icon{--mdc-icon-size:44px}.busy .ring{animation:pulse 1.6s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 16px #38bdf81c}}
.prev{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}.prev img,.prev div{width:84px;height:112px;object-fit:cover;border-radius:12px;border:1px solid var(--line);display:grid;place-items:center}
.photo{width:100%;border-radius:14px;background:#fff}
.toast{position:fixed;left:50%;bottom:96px;transform:translateX(-50%);z-index:20;background:#1e2d55;border:1px solid var(--line);padding:12px 18px;border-radius:15px;box-shadow:0 14px 44px #000b;width:max-content;max-width:calc(100vw - 32px)}
.toast.bad{background:#5a1f33}
dialog .msg{background:#5a1f33;border-radius:13px;padding:11px 14px;font-size:.92rem}
@media(max-width:860px){
  .hero{grid-template-columns:1fr;gap:22px;padding:22px}.two{grid-template-columns:1fr;gap:0}
  nav{position:fixed;z-index:10;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom))}
  nav button{flex:1;flex-direction:column;gap:2px;padding:7px 2px;font-size:.74rem}nav em{position:absolute;top:2px;left:calc(50% + 8px)}
}
@media(max-width:520px){.wrap{padding:12px 12px 120px}.wr{grid-template-columns:104px 1fr 88px;font-size:.84rem;gap:9px}.row{padding:10px 12px;gap:10px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
`;

class FinanzCockpitPanel extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this._tab = "overview";
    this._filter = "open";
    this._limit = 60;
    this._pages = [];
    this.shadowRoot.innerHTML = `<style>${CSS}</style><div class="root"><main class="wrap"></main></div><dialog></dialog><div class="toast" role="status" hidden></div>`;
    this._main = this.shadowRoot.querySelector("main");
    this._dialog = this.shadowRoot.querySelector("dialog");
    this._toastEl = this.shadowRoot.querySelector(".toast");
    this.shadowRoot.addEventListener("click", (ev) => this._click(ev));
    this.shadowRoot.addEventListener("submit", (ev) => this._submit(ev));
    this.shadowRoot.addEventListener("change", (ev) => this._change(ev));
    this._dialog.addEventListener("cancel", (ev) => this._busy && ev.preventDefault());
    this._dialog.addEventListener("close", () => this._cleanDialog());
  }

  set hass(hass) {
    const first = !this._hass;
    this._hass = hass;
    if (first) {
      hass.loadBackendTranslation?.("exceptions", DOMAIN);
      if (this.isConnected) this._connect();
    }
  }

  set narrow(value) {
    if (this._narrow !== value) { this._narrow = value; this._render(); }
  }

  connectedCallback() { if (this._hass) this._connect(); }

  disconnectedCallback() {
    this._unsub?.then((stop) => stop()).catch(() => {});
    this._unsub = undefined;
  }

  _connect() {
    if (this._unsub) return;
    this._render();
    this._unsub = this._hass.connection.subscribeMessage(
      (data) => { this._data = data; this._error = undefined; this._render(); },
      { type: `${DOMAIN}/subscribe` },
    );
    this._unsub.catch((err) => { this._error = err; this._render(); });
  }

  // --- helpers ---------------------------------------------------------------

  get t() { return TEXT[this._lang.startsWith("de") ? "de" : "en"]; }
  get _lang() { return this._hass?.locale?.language || this._hass?.language || "en"; }

  _money(value, digits = 2, currency = this._data.currency) {
    if (value === null || value === undefined) return "–";
    return new Intl.NumberFormat(this._lang, { style: "currency", currency, minimumFractionDigits: digits, maximumFractionDigits: digits }).format(value);
  }

  _day(iso, options = { day: "2-digit", month: "2-digit" }) {
    return new Date(`${iso.slice(0, 10)}T12:00:00`).toLocaleDateString(this._lang, options);
  }

  _monthName(number, style = "long") {
    return new Date(2026, number - 1, 15).toLocaleDateString(this._lang, { month: style });
  }

  _budget(id) { return this._data.budgets.find((b) => b.id === id); }
  _call(command, data = {}) { return this._hass.callWS({ type: `${DOMAIN}/${command}`, ...data }); }

  _message(err) {
    const key = err?.translation_key;
    const text = key && this._hass.localize(`component.${DOMAIN}.exceptions.${key}.message`, err.translation_placeholders || {});
    return text || err?.message || this.t.failed;
  }

  _toast(text, bad = false, undo = undefined) {
    clearTimeout(this._timer);
    this._toastEl.textContent = text;
    this._undo = undo;
    if (undo) this._toastEl.insertAdjacentHTML("beforeend", ` <button class="btn sm" data-do="undo" style="margin-left:10px">${this.t.undo}</button>`);
    this._toastEl.className = `toast${bad ? " bad" : ""}`;
    this._toastEl.hidden = false;
    this._timer = setTimeout(() => { this._toastEl.hidden = true; }, 5000);
  }

  // --- pages -----------------------------------------------------------------

  _render() {
    if (!this._hass) return;
    const t = this.t;
    if (!this._data) {
      const text = this._error ? (this._error.code === "unauthorized" ? t.denied : this._message(this._error)) : t.loading;
      this._main.innerHTML = `${this._head()}<div class="empty">${esc(text)}</div>`;
      return;
    }
    const tabs = [["overview", "mdi:view-dashboard-outline"], ["bookings", "mdi:swap-horizontal"], ["receipts", "mdi:receipt-text-outline"], ["plan", "mdi:calendar-check-outline"]];
    const count = this._data.summary.open_count;
    // Keep the keyboard focus when new data arrives.
    const focus = this.shadowRoot.activeElement?.closest?.("main [data-do]");
    const again = focus && [focus.dataset.do, focus.dataset.id];
    this._main.innerHTML = `${this._head()}<nav>${tabs.map(([id, icon]) => `<button data-do="tab" data-id="${id}"${id === this._tab ? ' aria-current="page"' : ""}><ha-icon icon="${icon}"></ha-icon><span>${t[id]}</span>${id === "bookings" && count ? `<em>${count}</em>` : ""}</button>`).join("")}</nav>${this[`_${this._tab}`]()}`;
    if (again) [...this._main.querySelectorAll("[data-do]")].find((el) => el.dataset.do === again[0] && el.dataset.id === again[1])?.focus({ preventScroll: true });
  }

  _head() {
    const t = this.t;
    return `<div class="top">${this._narrow ? `<button class="sq" data-do="menu" aria-label="${t.menu}"><ha-icon icon="mdi:menu"></ha-icon></button>` : ""}<h1>${t.title}</h1>${this._data ? `<button class="sq cam" data-do="scan" aria-label="${t.scan}" title="${t.scan}"><ha-icon icon="mdi:camera"></ha-icon></button>` : ""}</div>`;
  }

  _section(icon, title, side = "") {
    return `<div class="sec"><h2><ha-icon icon="${icon}"></ha-icon>${title}</h2>${side}</div>`;
  }

  _overview() {
    const t = this.t, d = this._data, s = d.summary;
    const top = Math.max(s.income, s.fixed, s.reserve, s.budgets_planned, 1);
    const line = (label, value, color, title = "") => `<div class="wr"${title ? ` title="${esc(title)}"` : ""}><span>${label}</span><div class="bar"><i style="width:${Math.min(100, Math.max(0, (value / top) * 100))}%;background:${color}"></i></div><b>${this._money(value)}</b></div>`;
    const setup = d.setup;
    const steps = [["bank", t.stepBank, "bank"], ["ai", t.stepAi, "settings"], ["income", t.stepIncome, "new-income"], ["fixed", t.stepFixed, "new-expense"], ["budgets", t.stepBudgets, "plan"]];
    const max = Math.max(...s.history.map((h) => h.spent), 1);
    return `
      ${steps.every(([key]) => setup[key]) ? "" : `<div class="card" style="margin-top:18px"><b>${t.start}</b><div class="steps">${steps.map(([key, label, action]) => (setup[key] ? `<div class="step done"><ha-icon icon="mdi:check-circle"></ha-icon>${label}</div>` : `<button class="step" data-do="step" data-id="${action}"><ha-icon icon="mdi:circle-outline"></ha-icon>${label}</button>`)).join("")}</div></div>`}
      <div class="card hero" style="margin-top:18px">
        <div><div class="k">${t.free}</div><div class="big ${s.free < 0 ? "neg" : "pos"}">${this._money(s.free)}</div><div class="sub">${t.freeSub}</div></div>
        <div class="wf">${line(t.income, s.income, "var(--ok)")}${line(t.fixed, s.fixed, "#818cf8")}${line(t.reserve, s.reserve, "#a78bfa", t.reserveInfo)}${line(t.budgets, s.budgets_planned, "var(--ac)")}${s.unassigned ? line(t.loose, s.unassigned, "var(--warn)") : ""}</div>
      </div>
      ${this._section("mdi:bank", t.accounts, d.total_balance === null ? "" : `<small>${t.total} <b style="color:var(--tx)">${this._money(d.total_balance)}</b></small>`)}
      ${d.accounts.length ? `<div class="grid">${d.accounts.map((a) => this._account(a)).join("")}</div>` : `<div class="empty">${t.noAccounts}</div>`}
      ${this._section("mdi:chart-donut", t.budgets, `<small>${this._monthName(+s.month.slice(5))}</small>`)}
      <div class="grid">${d.budgets.map((b) => this._budgetTile(b)).join("")}</div>
      <div class="two"><div>
        ${this._section("mdi:calendar-clock", t.due, s.upcoming.length ? `<small>${this._money(s.upcoming_total)}</small>` : "")}
        ${s.upcoming.length ? `<div class="list">${s.upcoming.map((u) => `<div class="row"><span class="dt">${this._day(u.due)}</span><div class="mid"><b>${esc(u.name)}</b>${u.overdue ? `<small class="neg">${t.overdue}</small>` : ""}</div><span class="amt">${this._money(u.amount)}</span><button class="btn sm" data-do="paid" data-id="${esc(u.id)}" data-due="${u.due}" aria-label="${esc(u.name)}: ${t.paid}"><ha-icon icon="mdi:check"></ha-icon></button></div>`).join("")}</div>` : `<div class="empty">${t.noneDue}</div>`}
      </div><div>
        ${this._section("mdi:chart-bar", t.history)}
        <div class="card"><div class="hist">${s.history.map((h) => `<div><b>${this._money(h.spent, 0)}</b><i style="height:${Math.max(0, (h.spent / max) * 68)}%"></i>${this._monthName(+h.month.slice(5), "short")}</div>`).join("")}</div><div class="sub" style="margin-top:12px">${t.historySub}</div></div>
      </div></div>`;
  }

  _account(a) {
    const t = this.t;
    const chips = [];
    if (a.error) chips.push(`<span class="chip bad" title="${esc(a.error)}">${t.bankError}</span>`);
    if (a.stale) chips.push(`<span class="chip warn">${t.stale}</span>`);
    if (a.consent_days !== null && a.consent_days <= 14) chips.push(`<span class="chip warn">${t.consent(a.consent_days)}</span>`);
    if (a.bank && !chips.length) chips.push(`<span class="chip">${esc(a.bank)}</span>`);
    return `<button class="tile" data-do="more" data-id="${esc(a.entity_id)}"><div class="t"><ha-icon icon="mdi:bank-outline" style="color:#93c5fd"></ha-icon><span>${esc(a.name)}</span></div><div class="v ${a.balance < 0 ? "neg" : ""}">${a.balance === null ? t.noValue : this._accountMoney(a)}</div><div class="chips">${chips.join("")}</div></button>`;
  }

  _accountMoney(a) {
    try { return this._money(a.balance, 2, a.currency); } catch (_err) { return `${a.balance} ${esc(a.currency)}`; }
  }

  _budgetTile(b) {
    const t = this.t, spent = this._data.summary.spent[b.id] || 0;
    const over = spent - b.amount;
    const share = b.amount ? spent / b.amount : 0;
    const color = !b.amount ? b.color : share > 1 ? "var(--bad)" : share > 0.85 ? "var(--warn)" : b.color;
    return `<button class="tile" data-do="budget" data-id="${esc(b.id)}" style="--c:${esc(b.color)}"><div class="t"><div class="pi"><ha-icon icon="${esc(b.icon)}"></ha-icon></div><span><b>${esc(b.name)}</b></span></div><div class="bar" style="height:9px"><i style="width:${Math.max(0, Math.min(100, share * 100))}%;background:${color}"></i></div><div style="display:flex;justify-content:space-between;gap:8px;font-size:.85rem"><span>${b.amount ? t.spentOf(this._money(spent), this._money(b.amount, 0)) : this._money(spent)}</span><span class="${b.amount && over > 0 ? "neg" : "sub"}">${b.amount ? (over > 0 ? t.over(this._money(over)) : t.left(this._money(-over))) : t.noLimit}</span></div></button>`;
  }

  _bookings() {
    const t = this.t, d = this._data;
    const found = d.suggestions;
    const all = d.transactions;
    const open = all.filter((b) => b.status === "open" && !b.receipt);
    const list = this._filter === "open" ? open : all;
    const last = d.last_sync ? t.lastSync(new Date(d.last_sync).toLocaleString(this._lang, { dateStyle: "short", timeStyle: "short" })) : t.never;
    return `
      ${found.length ? `${this._section("mdi:creation-outline", t.found, `<small>${t.foundSub}</small>`)}<div class="list">${found.map((s) => `<div class="row" style="flex-wrap:wrap"><ha-icon icon="${s.kind === "income" ? "mdi:cash-plus" : "mdi:autorenew"}" style="color:${s.kind === "income" ? "var(--ok)" : "#a78bfa"}"></ha-icon><div class="mid" style="min-width:150px"><b>${esc(s.name)}</b><small>${this._money(s.amount)} · ${t.monthsSeen(s.months)}</small></div><div class="btns"><button class="btn sm" data-do="dismiss" data-id="${esc(s.key)}">${t.dismiss}</button><button class="btn sm pri" data-do="take" data-id="${esc(s.key)}">${t.take}</button></div></div>`).join("")}</div>` : ""}
      ${this._section("mdi:swap-horizontal", t.bookings, `<div class="btns"><small>${last}</small><button class="btn sm" data-do="sync"${d.syncing || !d.setup.bank ? " disabled" : ""}><ha-icon icon="mdi:refresh"></ha-icon>${d.syncing ? t.syncing : t.sync}</button></div>`)}
      <div class="btns" style="margin-bottom:12px"><button class="btn sm ${this._filter === "open" ? "pri" : ""}" data-do="filter" data-id="open" aria-pressed="${this._filter === "open"}">${t.openOnly} (${open.length})</button><button class="btn sm ${this._filter === "all" ? "pri" : ""}" data-do="filter" data-id="all" aria-pressed="${this._filter === "all"}">${t.all} (${all.length})</button></div>
      ${list.length ? `<div class="list">${list.slice(0, this._limit).map((b) => this._booking(b)).join("")}</div>${list.length > this._limit ? `<div class="btns" style="justify-content:center;margin-top:14px"><button class="btn" data-do="more-rows">+ ${Math.min(60, list.length - this._limit)}</button></div>` : ""}` : `<div class="empty">${all.length ? t.noOpen : t.noBookings}</div>`}`;
  }

  _booking(b) {
    const t = this.t, budget = this._budget(b.ref);
    const fixed = b.status === "fixed" && this._data.fixed.find((f) => f.id === b.ref);
    const chip = b.receipt ? `<span class="chip ok">${t.withReceipt}</span>` : budget ? `<span class="chip">${esc(budget.name)}</span>` : fixed ? `<span class="chip ok">${esc(fixed.name)}</span>`
      : b.status === "open" ? `<span class="chip warn">${t.loose}</span>` : `<span class="chip">${{ ignored: t.ignored, transfer: t.transferTag, income: t.incomeTag }[b.status] || ""}</span>`;
    return `<button class="row" data-do="booking" data-id="${esc(b.id)}"><span class="dt">${this._day(b.date)}</span><div class="mid"><b>${esc(b.name || b.text || "–")}</b><div class="chips" style="margin-top:3px">${chip}</div></div><span class="amt ${b.amount > 0 ? "pos" : ""}">${this._money(b.amount)}</span></button>`;
  }

  _receipts() {
    const t = this.t, d = this._data;
    return `<div class="card scan" style="margin-top:18px"><div class="ring"><ha-icon icon="mdi:receipt-text-plus-outline"></ha-icon></div><div class="sub" style="max-width:460px">${d.setup.ai ? t.scanHint : t.aiMissing}</div><div class="btns" style="justify-content:center"><button class="btn pri" data-do="scan"${d.setup.ai ? "" : " disabled"}><ha-icon icon="mdi:camera"></ha-icon>${t.scan}</button><button class="btn" data-do="new-receipt">${t.addReceipt}</button></div></div>
      ${this._section("mdi:receipt-text-outline", t.receipts)}
      ${d.receipts.length ? `<div class="list">${d.receipts.slice(0, this._limit).map((r) => `<button class="row" data-do="receipt" data-id="${esc(r.id)}"><span class="dt">${this._day(r.date)}</span><div class="mid"><b>${esc(r.store)}</b><div class="chips" style="margin-top:3px">${this._receiptChips(r)}</div></div><span class="amt">${this._money(r.total)}</span></button>`).join("")}</div>${d.receipts.length > this._limit ? `<div class="btns" style="justify-content:center;margin-top:14px"><button class="btn" data-do="more-rows">+ ${Math.min(60, d.receipts.length - this._limit)}</button></div>` : ""}` : `<div class="empty">${t.noReceipts}</div>`}`;
  }

  _receiptChips(r) {
    const t = this.t;
    const names = [...new Set(r.items.map((i) => this._budget(i.budget)?.name || t.unassigned))];
    return `${r.date_guessed ? `<span class="chip warn">${t.dateGuessed}</span>` : ""}${r.transaction ? `<span class="chip ok">${t.linked}</span>` : ""}${names.slice(0, 2).map((n) => `<span class="chip">${esc(n)}</span>`).join("")}${names.length > 2 ? `<span class="chip">+${names.length - 2}</span>` : ""}`;
  }

  _plan() {
    const t = this.t, d = this._data, s = d.summary;
    const per = { monthly: 1, quarterly: 3, halfyearly: 6, yearly: 12 };
    const rows = (kind) => d.fixed.filter((f) => f.kind === kind).sort((a, b) => b.amount / per[b.rhythm] - a.amount / per[a.rhythm]);
    const row = (f) => `<button class="row" data-do="fixed" data-id="${esc(f.id)}"><div class="mid"><b>${esc(f.name)}</b><small>${t[f.rhythm]}${f.rhythm === "monthly" ? "" : ` · ${this._dueMonths(f, per[f.rhythm])}`} · ${String(f.day).padStart(2, "0")}.${f.last_paid ? ` · ${t.lastPaid(this._day(f.last_paid))}` : ""}</small></div><span class="amt ${f.kind === "income" ? "pos" : ""}">${this._money(f.amount)}</span></button>`;
    const income = rows("income"), expense = rows("expense");
    const add = (id, label) => `<button class="btn sm" data-do="${id}"><ha-icon icon="mdi:plus"></ha-icon>${label}</button>`;
    return `
      ${this._section("mdi:cash-plus", t.income, add("new-income", t.addIncome))}
      ${income.length ? `<div class="list">${income.map(row).join("")}</div>` : `<div class="empty">${t.noIncome}</div>`}
      ${this._section("mdi:calendar-sync-outline", t.fixed, `<div class="btns"><small>${this._money(s.fixed + s.reserve)} ${t.perMonth} · ${this._money(s.yearly, 0)} ${t.perYear}</small>${add("new-expense", t.addFixed)}</div>`)}
      ${expense.length ? `<div class="list">${expense.map(row).join("")}</div>` : `<div class="empty">${t.noFixed}</div>`}
      ${this._section("mdi:chart-donut", t.budgets, `<div class="btns"><small>${this._money(d.budgets.reduce((sum, b) => sum + b.amount, 0), 0)} ${t.perMonth}</small>${add("new-budget", t.addBudget)}</div>`)}
      <div class="grid">${d.budgets.map((b) => `<button class="tile" data-do="budget" data-id="${esc(b.id)}" style="--c:${esc(b.color)}"><div class="t"><div class="pi"><ha-icon icon="${esc(b.icon)}"></ha-icon></div><span><b>${esc(b.name)}</b></span><b>${this._money(b.amount, 0)}</b></div><div class="sub">${esc(b.hint)}</div></button>`).join("")}</div>`;
  }

  _dueMonths(f, step) {
    const months = [];
    for (let m = ((f.month - 1) % step) + 1; m <= 12; m += step) months.push(this._monthName(m, "short"));
    return months.join(", ");
  }

  // --- dialogs ---------------------------------------------------------------

  _open(html) {
    this._dialog.innerHTML = html;
    this._confirm = false;
    if (!this._dialog.open) this._dialog.showModal();
    this._dialog.scrollTop = 0;
  }

  _cleanDialog() {
    this._dialog.innerHTML = "";
    for (const page of this._pages) if (page.url) URL.revokeObjectURL(page.url);
    this._pages = [];
    if (this._photo) URL.revokeObjectURL(this._photo);
    this._photo = undefined;
  }

  _title(text) {
    return `<h3><span>${text}</span><button type="button" class="sq" data-do="close" aria-label="${this.t.close}"><ha-icon icon="mdi:close"></ha-icon></button></h3>`;
  }

  _footer(id, kind) {
    const t = this.t;
    return `<div class="msg" role="alert" hidden></div><div class="btns" style="justify-content:flex-end">${id ? `<button type="button" class="btn dan" data-do="delete" data-id="${esc(id)}" data-kind="${kind}" style="margin-right:auto">${t.del}</button>` : ""}<button type="button" class="btn" data-do="close">${t.cancel}</button><button class="btn pri">${t.save}</button></div>`;
  }

  _fixedDialog(f) {
    const t = this.t;
    const option = (value, label, now) => `<option value="${value}"${String(value) === String(now) ? " selected" : ""}>${label}</option>`;
    this._open(`<form data-kind="fixed" data-id="${esc(f.id)}">${this._title(f.kind === "income" ? t.income : t.fixed)}<input type="hidden" name="kind" value="${f.kind}">
      <label class="f">${t.name}<input name="name" required maxlength="80" value="${esc(f.name)}"></label>
      <div class="fg"><label class="f">${t.amount}<input name="amount" type="number" inputmode="decimal" step="0.01" min="0" required value="${f.amount ?? ""}"></label>
      <label class="f">${t.day}<input name="day" type="number" inputmode="numeric" min="1" max="31" required value="${f.day || 1}"></label>
      <label class="f">${t.rhythm}<select name="rhythm">${["monthly", "quarterly", "halfyearly", "yearly"].map((r) => option(r, t[r], f.rhythm)).join("")}</select></label>
      <label class="f" data-month${!f.rhythm || f.rhythm === "monthly" ? " hidden" : ""}>${t.firstMonth}<select name="month">${Array.from({ length: 12 }, (_x, i) => option(i + 1, this._monthName(i + 1), f.month || 1)).join("")}</select></label></div>
      <label class="f">${t.match}<input name="match" maxlength="200" value="${esc(f.match)}"><small>${t.matchHint}</small></label>${this._footer(f.id, "fixed")}</form>`);
  }

  _budgetDialog(b) {
    const t = this.t;
    const icons = ICONS.includes(b.icon) ? ICONS : [b.icon, ...ICONS];
    const colors = COLORS.includes(b.color) ? COLORS : [b.color, ...COLORS];
    this._open(`<form data-kind="budgets" data-id="${esc(b.id)}">${this._title(b.id ? esc(b.name) : t.addBudget)}
      <div class="fg"><label class="f">${t.name}<input name="name" required maxlength="80" value="${esc(b.name)}"></label>
      <label class="f">${t.amount} ${t.perMonth}<input name="amount" type="number" inputmode="decimal" step="0.01" min="0" required value="${b.amount ?? ""}"></label></div>
      <label class="f">${t.hint}<input name="hint" maxlength="200" value="${esc(b.hint)}"><small>${t.hintHint}</small></label>
      <div class="f k">${t.color}<div class="opts" style="margin-top:8px">${colors.map((c) => `<label><input type="radio" name="color" value="${esc(c)}" aria-label="${esc(c)}"${c === b.color ? " checked" : ""}><span style="background:${esc(c)}"></span></label>`).join("")}</div></div>
      <div class="f k">${t.icon}<div class="opts" style="margin-top:8px">${icons.map((i) => `<label><input type="radio" name="icon" value="${esc(i)}" aria-label="${esc(i.slice(4))}"${i === b.icon ? " checked" : ""}><span><ha-icon icon="${esc(i)}"></ha-icon></span></label>`).join("")}</div></div>
      ${this._footer(b.id, "budgets")}</form>`);
  }

  _line(item = {}) {
    const t = this.t;
    return `<div class="li"><input data-n aria-label="${t.name}" maxlength="80" required value="${esc(item.name)}"><input data-a aria-label="${t.amount}" type="number" inputmode="decimal" step="0.01" required value="${item.amount ?? ""}"><button type="button" class="sq" data-do="remove-line" aria-label="${t.del}"><ha-icon icon="mdi:trash-can-outline"></ha-icon></button><select data-b aria-label="${t.budgets}"><option value="">${t.unassigned}</option>${this._data.budgets.map((b) => `<option value="${esc(b.id)}"${b.id === item.budget ? " selected" : ""}>${esc(b.name)}</option>`).join("")}</select></div>`;
  }

  _receiptDialog(r) {
    const t = this.t;
    this._open(`<form data-kind="receipts" data-id="${esc(r.id)}">${this._title(r.id ? esc(r.store) : t.addReceipt)}
      ${r.rest ? `<div class="chips"><span class="chip warn">${t.rest}: ${this._money(r.rest)}</span></div>` : ""}
      <label class="f">${t.store}<input name="store" required maxlength="80" value="${esc(r.store)}"></label>
      <div class="fg"><label class="f">${t.date}<input name="date" type="date" required value="${esc(r.date)}">${r.date_guessed ? `<small class="neg">${t.dateGuessed}</small>` : ""}</label><label class="f">${t.amount}<input name="total" type="number" inputmode="decimal" step="0.01" required value="${r.total ?? ""}"></label></div>
      ${r.files?.length ? `<div class="btns">${r.files.map((f, n) => `<button type="button" class="btn sm" data-do="photo" data-id="${esc(f)}"><ha-icon icon="mdi:image-outline"></ha-icon>${r.files.length > 1 ? t.page(n + 1) : t.showPhoto}</button>`).join("")}</div><div data-photo></div>` : ""}
      <b>${t.positions}</b><div class="list" data-lines>${(r.items || []).map((i) => this._line(i)).join("")}</div>
      <button type="button" class="btn sm" data-do="add-line" style="justify-self:start"><ha-icon icon="mdi:plus"></ha-icon>${t.addLine}</button>${this._footer(r.id, "receipts")}</form>`);
  }

  _bookingDialog(b) {
    const t = this.t, out = b.amount < 0;
    const action = (id, icon, label) => `<button data-do="${id}" data-id="${esc(b.id)}"><ha-icon icon="${icon}"></ha-icon><span>${label}</span></button>`;
    this._open(`<div class="in">${this._title(t.assign)}<div><b>${esc(b.name || "–")}</b><div class="sub" style="overflow-wrap:anywhere">${esc(b.text)}</div><div style="margin-top:6px"><b class="${out ? "" : "pos"}">${this._money(b.amount)}</b> <span class="sub">· ${this._day(b.date, { dateStyle: "medium" })}</span></div></div>
      ${b.receipt ? `<span class="chip ok" style="justify-self:start">${t.linked}</span>` : `<div class="pick">${this._data.budgets.map((x) => `<button data-do="assign" data-id="${esc(b.id)}" data-ref="${esc(x.id)}" style="--c:${esc(x.color)}"><div class="pi"><ha-icon icon="${esc(x.icon)}"></ha-icon></div><span>${esc(x.name)}</span></button>`).join("")}</div>
      ${out ? `<label class="ck"><input type="checkbox" data-learn checked>${t.learn}</label>` : ""}
      <div class="pick">${action("as-fixed", "mdi:autorenew", out ? t.asFixed : t.asIncome)}${action("ignore", "mdi:eye-off-outline", t.ignore)}${action("transfer", "mdi:bank-transfer", t.transfer)}${["open", "income"].includes(b.status) ? "" : action("unassign", "mdi:undo", t.reset)}</div>`}
      <div class="msg" role="alert" hidden></div></div>`);
  }

  _scanDialog(message = "") {
    const t = this.t, n = this._pages.length;
    // Two inputs: "capture" opens the camera at once but hides the photo library on phones.
    this._open(`<div class="in${this._busy ? " busy" : ""}">${this._busy ? `<h3><span>${t.scan}</span></h3>` : this._title(t.scan)}<div class="scan" aria-live="polite">
      ${n ? `<div class="prev">${this._pages.map((p) => (p.url ? `<img src="${p.url}" alt="">` : `<div><ha-icon icon="mdi:file-pdf-box"></ha-icon></div>`)).join("")}</div>` : `<div class="ring"><ha-icon icon="mdi:camera"></ha-icon></div>`}
      ${this._busy ? `<b>${t.reading}</b><div class="sub">${t.readingSub}</div>` : n ? `<b>${t.pages(n)}</b>` : `<div class="sub">${t.scanHint}</div>`}</div>
      <div class="msg" role="alert"${message ? "" : " hidden"}>${esc(message)}</div>
      ${this._busy ? "" : `<div class="btns" style="justify-content:center">${n < 6 ? `<button class="btn ${n ? "" : "pri"}" data-do="camera"><ha-icon icon="mdi:camera"></ha-icon>${n ? t.addPage : t.camera}</button><button class="btn" data-do="file"><ha-icon icon="mdi:file-image-outline"></ha-icon>${t.file}</button>` : ""}${n ? `<button class="btn pri" data-do="read"><ha-icon icon="mdi:creation-outline"></ha-icon>${t.read}</button>` : ""}</div>`}
      <input type="file" data-cam accept="image/*" capture="environment" hidden><input type="file" data-file accept="image/*,application/pdf" multiple hidden></div>`);
  }

  // --- scanning --------------------------------------------------------------

  async _addFiles(files) {
    let message = "";
    for (const file of [...files].slice(0, 6 - this._pages.length)) {
      const isPdf = file.type === "application/pdf";
      const blob = isPdf ? file : await this._shrink(file).catch(() => null);
      if (!blob) message = this.t.failed;
      else if (blob.size > 12 * 1024 * 1024) message = this.t.tooBig;
      else this._pages.push({ blob, url: isPdf ? null : URL.createObjectURL(blob) });
    }
    this._scanDialog(message);
  }

  /* Phone photos are far larger than the AI needs. This also turns HEIC into JPEG and drops the location. */
  async _shrink(file) {
    const url = URL.createObjectURL(file);
    try {
      const img = new Image();
      img.src = url;
      await img.decode();
      const scale = Math.min(1, 2400 / Math.max(img.naturalWidth, img.naturalHeight));
      const canvas = document.createElement("canvas");
      canvas.width = Math.round(img.naturalWidth * scale);
      canvas.height = Math.round(img.naturalHeight * scale);
      const context = canvas.getContext("2d");
      context.fillStyle = "#fff";
      context.fillRect(0, 0, canvas.width, canvas.height);
      context.drawImage(img, 0, 0, canvas.width, canvas.height);
      return await new Promise((done) => canvas.toBlob(done, "image/jpeg", 0.88));
    } finally {
      URL.revokeObjectURL(url);
    }
  }

  async _read() {
    this._busy = true;
    this._scanDialog();
    try {
      const files = [];
      for (const page of this._pages) {
        const answer = await this._hass.fetchWithAuth(`/api/${DOMAIN}/upload`, { method: "POST", body: page.blob, headers: { "Content-Type": page.blob.type } });
        if (!answer.ok) throw new Error(answer.status === 413 ? this.t.tooBig : this.t.failed);
        files.push((await answer.json()).file);
      }
      const result = await this._call("scan", { files });
      this._busy = false;
      this._tab = "receipts";
      this._toast(result.duplicate ? this.t.duplicate : this.t.scanned);
      this._dialog.close();
      this._render();
      const receipt = this._data.receipts.find((r) => r.id === result.id);
      // The close event comes later and would empty a dialog opened right now.
      if (receipt) setTimeout(() => this._receiptDialog(receipt), 60);
    } catch (err) {
      this._busy = false;
      this._scanDialog(this._message(err));
    }
  }

  // --- events ----------------------------------------------------------------

  _change(ev) {
    const el = ev.target;
    if (el.name === "rhythm") this._dialog.querySelector("[data-month]").hidden = el.value === "monthly";
    if (el.type === "file" && el.files.length) this._addFiles(el.files);
  }

  async _submit(ev) {
    ev.preventDefault();
    const form = ev.target, kind = form.dataset.kind;
    const item = Object.fromEntries(new FormData(form));
    if (form.dataset.id) item.id = form.dataset.id;
    for (const key of ["amount", "total", "day", "month"]) if (key in item) item[key] = Number(item[key]);
    if (kind === "receipts") {
      item.items = [...form.querySelectorAll(".li")].map((el) => ({
        name: el.querySelector("[data-n]").value, amount: Number(el.querySelector("[data-a]").value), budget: el.querySelector("[data-b]").value || null,
      }));
    }
    await this._try(async () => {
      await this._call("save", { kind, item });
      if (kind === "fixed" && this._suggestion) await this._call("dismiss", { key: this._suggestion });
      this._dialog.close();
    });
  }

  async _try(run) {
    try {
      await run();
    } catch (err) {
      const box = this._dialog.open && this._dialog.querySelector(".msg");
      if (box) { box.textContent = this._message(err); box.hidden = false; } else this._toast(this._message(err), true);
    }
  }

  _assign(status, ref = null) {
    const learn = !!this._dialog.querySelector("[data-learn]")?.checked && status !== "transfer" && status !== "open";
    return this._try(async () => {
      await this._call("assign", { transaction: this._current, status, ref, learn });
      this._dialog.close();
    });
  }

  _go(path) {
    history.pushState(null, "", path);
    window.dispatchEvent(new CustomEvent("location-changed", { detail: { replace: false } }));
  }

  _click(ev) {
    const el = ev.target.closest?.("[data-do]");
    if (!el || el.disabled) return;
    const { id } = el.dataset, d = this._data, find = (list) => list.find((x) => x.id === id);
    const newFixed = (kind) => { this._suggestion = undefined; this._fixedDialog({ kind, rhythm: "monthly", day: 1 }); };
    const show = (tab) => { this._tab = tab; this._limit = 60; this._render(); this.scrollIntoView({ block: "start" }); };
    const actions = {
      menu: () => this.dispatchEvent(new CustomEvent("hass-toggle-menu", { bubbles: true, composed: true })),
      tab: () => show(id),
      step: () => ({ bank: () => this._go("/config/integrations/dashboard/add?domain=enablebanking"), settings: () => this._go(`/config/integrations/integration/${DOMAIN}`), plan: () => show("plan"), "new-income": () => newFixed("income"), "new-expense": () => newFixed("expense") })[id](),
      more: () => this.dispatchEvent(new CustomEvent("hass-more-info", { detail: { entityId: id }, bubbles: true, composed: true })),
      filter: () => { this._filter = id; this._limit = 60; this._render(); },
      "more-rows": () => { this._limit += 60; this._render(); },
      scan: () => (d.setup.ai ? this._scanDialog() : this._toast(this.t.aiMissing, true)),
      camera: () => this._dialog.querySelector("[data-cam]").click(),
      file: () => this._dialog.querySelector("[data-file]").click(),
      read: () => this._read(),
      close: () => this._dialog.close(),
      paid: () => {
        const mark = (paid) => this._try(() => this._call("paid", { item_id: id, due: el.dataset.due, paid }));
        mark(true);
        this._toast(this.t.paid, false, () => mark(false));
      },
      undo: () => { this._toastEl.hidden = true; this._undo?.(); },
      sync: () => this._try(async () => this._toast(this.t.synced((await this._call("sync")).added))),
      dismiss: () => this._try(() => this._call("dismiss", { key: id })),
      take: () => { const s = d.suggestions.find((x) => x.key === id); this._suggestion = s.key; this._fixedDialog({ ...s, rhythm: "monthly" }); },
      "new-income": () => newFixed("income"),
      "new-expense": () => newFixed("expense"),
      "new-budget": () => this._budgetDialog({ icon: ICONS[0], color: COLORS[0] }),
      "new-receipt": () => this._receiptDialog({ date: d.today, items: [{}] }),
      fixed: () => { this._suggestion = undefined; this._fixedDialog(find(d.fixed)); },
      budget: () => this._budgetDialog(find(d.budgets)),
      receipt: () => this._receiptDialog(find(d.receipts)),
      booking: () => { this._current = id; this._bookingDialog(find(d.transactions)); },
      assign: () => this._assign("budget", el.dataset.ref),
      ignore: () => this._assign("ignored"),
      transfer: () => this._assign("transfer"),
      unassign: () => this._assign("open"),
      "as-fixed": () => { const b = find(d.transactions); this._suggestion = undefined; this._fixedDialog({ kind: b.amount < 0 ? "expense" : "income", rhythm: "monthly", month: +b.date.slice(5, 7), day: +b.date.slice(8), name: b.name, match: (b.name || "").toLowerCase(), amount: Math.abs(b.amount) }); },
      "add-line": () => { const lines = this._dialog.querySelector("[data-lines]"); lines.insertAdjacentHTML("beforeend", this._line()); lines.lastElementChild.querySelector("input").focus(); },
      "remove-line": () => el.closest(".li").remove(),
      photo: () => this._showPhoto(id),
      delete: () => {
        if (!this._confirm) { this._confirm = true; el.textContent = this.t.delAsk; return; }
        this._try(async () => { await this._call("delete", { kind: el.dataset.kind, item_id: id }); this._dialog.close(); });
      },
    };
    actions[el.dataset.do]?.();
  }

  _showPhoto(name) {
    return this._try(async () => {
      const answer = await this._hass.fetchWithAuth(`/api/${DOMAIN}/file/${name}`);
      if (!answer.ok) throw new Error(this.t.failed);
      if (this._photo) URL.revokeObjectURL(this._photo);
      this._photo = URL.createObjectURL(await answer.blob());
      const box = this._dialog.querySelector("[data-photo]");
      if (name.endsWith(".pdf")) window.open(this._photo, "_blank");
      else if (box) box.innerHTML = `<img class="photo" src="${this._photo}" alt="${this.t.showPhoto}">`;
    });
  }
}

if (!customElements.get("finanz-cockpit-panel")) customElements.define("finanz-cockpit-panel", FinanzCockpitPanel);
