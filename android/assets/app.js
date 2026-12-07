(() => {
'use strict';
let KEY = 'masrofi.v1';
const AKEY = 'masrofi.accts';
const DKEY = id => 'masrofi.v1:' + id;
const DEF_CATS = [
  { id: 'work', name: 'شغل', ic: 'work', bg: '#c3d6fb', deep: '#8fb2f2', hint: 'مشاوير ومنتجات', nameLabel: 'الاسم' },
  { id: 'home', name: 'بيت', ic: 'home', bg: '#fbd5b8', deep: '#f0b183', hint: 'مصروفات البيت', nameLabel: 'جبت ايه؟' },
  { id: 'me', name: 'شخصي', ic: 'me', bg: '#c4e8dc', deep: '#7fceb5', hint: 'مصاريفي', nameLabel: 'جبت إيه؟' },
  { id: 'mom', name: 'أمي', ic: 'mom', bg: '#f6c6d3', deep: '#ec9fb4', hint: 'لأمي', nameLabel: 'جبت إيه؟' },
];
const PALETTE = [['#c3d6fb', '#8fb2f2'], ['#fbd5b8', '#f0b183'], ['#c4e8dc', '#7fceb5'], ['#f6c6d3', '#ec9fb4'], ['#d9d6f7', '#a79ff0'], ['#f7e6a8', '#dfc257'], ['#cddfe8', '#8fb6c9'], ['#e3dcc9', '#bfa87d']];
const CAT_ICS = ['box', 'receipt', 'cash', 'bus', 'car', 'metro', 'save', 'spark', 'flag', 'home', 'me', 'work'];
const cloneCats = () => DEF_CATS.map(c => Object.assign({}, c));
const catsOf = () => (S && S.cats && S.cats.length ? S.cats : DEF_CATS);
const catOf = id => catsOf().find(c => c.id === id) || catsOf()[0] || DEF_CATS[0];
const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, t) => '#' + hx(a).map((v, i) => { const w = Math.round(v + (hx(b)[i] - v) * t).toString(16); return w.length < 2 ? '0' + w : w; }).join('');
const catLight = c => mix(c.bg, '#ffffff', 0.4);
const catInk = c => mix(c.deep, '#1e2a49', 0.42);
const isDk = () => window.__theme === 'dark';
const cbg = c => isDk() ? mix(c.deep, '#17213a', 0.62) : c.bg;
const cfg = c => isDk() ? mix(c.bg, '#ffffff', 0.15) : '';
const dotSt = c => 'background:' + cbg(c) + (isDk() ? ';color:' + cfg(c) : '');
const sugList = (q, cat, kind) => {
  const all = S.expenses.concat(...(S.archive || []).map(a => a.expenses || []));
  const seen = new Set(), out = [];
  q = (q || '').trim().toLowerCase();
  all.slice().sort((x, y) => y.ts - x.ts).forEach(e => {
    if (cat === 'work' && e.kind !== kind) return;
    if (cat !== 'work' && e.cat !== cat) return;
    const t = (e.title || '').trim(); if (!t || seen.has(t)) return; seen.add(t);
    const l = t.toLowerCase(); if (q && (l === q || l.indexOf(q) < 0)) return;
    out.push(t);
  });
  return out.slice(0, 6);
};
const sugHtml = () => sheet && sheet.type === 'flow' ? sugList(sheet.name, sheet.cat, sheet.kind).map(n => `<button class="chip q" data-act="qname" data-n="${esc(n)}">${esc(n)}</button>`).join('') : '';
const KINDS = [
  { id: 'trip', label: 'مشوار', ic: 'bus', sub: 'اسم المشوار وبعدين المواصلات' },
  { id: 'product', label: 'منتج', ic: 'box', sub: 'اسم المنتج والسعر' },
];
const TRANSPORT = [
  { id: 'ميكروباص', ic: 'bus' }, { id: 'أوبر', ic: 'car' }, { id: 'مترو', ic: 'metro' },
];
const P = {
  work:'<rect x="3" y="7.5" width="18" height="12" rx="3"/><path d="M8.5 7.5V6a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2v1.5M3 13h18"/>',
  home:'<path d="M4 11l8-6.5 8 6.5v7.5a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5z"/><path d="M10 20v-5h4v5"/>',
  me:'<circle cx="12" cy="8" r="3.6"/><path d="M5 20c.8-3.6 3.6-5.5 7-5.5s6.2 1.9 7 5.5"/>',
  mom:'<path d="M12 20s-7.5-4.4-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.6-7.5 10-7.5 10z"/>',
  bus:'<rect x="4.5" y="4" width="15" height="13.5" rx="3.5"/><path d="M4.5 11h15M8 20.5v-3M16 20.5v-3"/><circle cx="8.5" cy="14.2" r=".6"/><circle cx="15.5" cy="14.2" r=".6"/>',
  car:'<path d="M5 15.5V13l1.8-4.5A2 2 0 0 1 8.7 7.3h6.6a2 2 0 0 1 1.9 1.2L19 13v2.5"/><rect x="4" y="13" width="16" height="4.5" rx="2"/><path d="M7 17.5V19M17 17.5V19"/>',
  metro:'<rect x="5.5" y="3.5" width="13" height="14" rx="4"/><path d="M5.5 11h13M9 21l1.8-3.5M15 21l-1.8-3.5"/><circle cx="9" cy="14.3" r=".6"/><circle cx="15" cy="14.3" r=".6"/>',
  box:'<path d="M12 3.5l8 4.2v8.6l-8 4.2-8-4.2V7.7z"/><path d="M4.3 7.9L12 12l7.7-4.1M12 12v8.3"/>',
  receipt:'<path d="M6 3.5h12v17l-2.4-1.6-1.8 1.6-1.8-1.6-1.8 1.6-1.8-1.6L6 20.5z"/><path d="M9 8.5h6M9 12h6"/>',
  save:'<path d="M12 20.5V12M12 12c0-3-2-5-5.5-5 0 3.2 2 5 5.5 5zM12 14.5c0-2.6 1.8-4.5 5-4.5 0 3-1.8 4.5-5 4.5z"/>',
  plus:'<path d="M12 5v14M5 12h14"/>',
  flag:'<path d="M5 21V4"/><path d="M5 4h12l-2.5 4L17 12H5"/>',
  spark:'<path d="M12 4l1.8 4.9L19 10.7l-5.2 1.8L12 17.5l-1.8-5L5 10.7l5.2-1.8z"/>',
  cash:'<rect x="3" y="6.5" width="18" height="11" rx="3"/><circle cx="12" cy="12" r="2.6"/><path d="M6.5 10v4M17.5 10v4"/>',
  undo:'<path d="M9 7L4.5 11.5 9 16"/><path d="M5 11.5h8a5.5 5.5 0 0 1 0 11" transform="translate(0 -3)"/>',
  check:'<path d="M5 12.5l4.5 4.5L19 7.5"/>',
  x:'<path d="M6 6l12 12M18 6L6 18"/>',
  trash:'<path d="M4.5 7h15M9.5 7V5a1.5 1.5 0 0 1 1.5-1.5h2A1.5 1.5 0 0 1 14.5 5v2M6.5 7l.8 11.2a2 2 0 0 0 2 1.8h5.4a2 2 0 0 0 2-1.8L17.5 7M10 11v5M14 11v5"/>',
  sun:'<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>',
  moon:'<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
  edit:'<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>',
  chev:'<path d="M6 9l6 6 6-6"/>',
  sync:'<path d="M4 11a8 8 0 0 1 14-4.5L20 9"/><path d="M20 4v5h-5"/><path d="M20 13a8 8 0 0 1-14 4.5L4 15"/><path d="M4 20v-5h5"/>',
  archive:'<rect x="3.5" y="4.5" width="17" height="4.5" rx="1.5"/><path d="M5 9v9a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V9M10 13h4"/>',
};
const ic = (n, sz = 22) => `<svg width="${sz}" height="${sz}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${P[n]}</svg>`;
const blank = () => ({ wallet: 0, savings: [], expenses: [], archive: [], cats: cloneCats() });
const loadAcc = () => {
  try { const a = JSON.parse(localStorage.getItem(AKEY)); if (a && a.list && a.list.length && a.active) return a; } catch (e) {}
  let s0 = null;
  try { s0 = JSON.parse(localStorage.getItem(KEY)); } catch (e) {}
  const id = 'a' + Date.now().toString(36);
  const a = { active: id, list: [{ id, name: s0 && typeof s0.wallet === 'number' ? 'أحمد' : '' }] };
  try { if (s0 && typeof s0.wallet === 'number') localStorage.setItem(DKEY(id), JSON.stringify(s0)); } catch (e) {}
  try { localStorage.setItem(AKEY, JSON.stringify(a)); } catch (e) {}
  return a;
};
const load = () => {
  try { const s = JSON.parse(localStorage.getItem(KEY)); if (s && typeof s.wallet === 'number') { if (!s.archive) s.archive = []; if (!s.cats || !s.cats.length) s.cats = cloneCats(); return s; } } catch (e) {}
  return blank();
};
let ACC = loadAcc();
KEY = DKEY(ACC.active);
const saveAcc = () => { try { localStorage.setItem(AKEY, JSON.stringify(ACC)); } catch (e) {} };
const isPrimary = () => !!(ACC.list[0] && ACC.list[0].id === ACC.active);
const accName = id => { const a = ACC.list.find(x => x.id === (id || ACC.active)); return a ? (a.name || '') : ''; };
const accObj = () => ACC.list.find(x => x.id === ACC.active) || {};
const hasPhoto = () => !!accObj().av;
const avaHtml = () => {
  const a = accObj();
  if (a.av) return `<img class="ava" src="${a.av}" alt="" width="48" height="48">`;
  if (isPrimary()) return '<img class="ava" src="avatar.jpg" alt="" width="48" height="48" decoding="async">';
  return `<div class="ava ava-l">${esc((accName() || '?').trim().charAt(0))}</div>`;
};
let S = load(); if (!S.archive) S.archive = [];
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} try { if (window.__sync) window.__sync.changed(); } catch (e) {} try { if (window.Android) (window.Android.sync(String(S.wallet), String(todayTotal())),window.Android.cats&&window.Android.cats(JSON.stringify(S.cats.map(function(c){return{id:c.id,name:c.name,bg:c.bg,deep:c.deep}})))); } catch (e) {} };
let reveal = false, lastTap = 0, upd = null;
let tab = 'home', sheet = null, shown = null, openCat = null, openItem = null, openArc = null, toastMsg = null, toastTimer = null;
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
const switchTo = id => {
  if (!ACC.list.some(a => a.id === id)) return;
  ACC.active = id; KEY = DKEY(id); saveAcc();
  S = load(); if (!S.archive) S.archive = []; if (!S.cats || !S.cats.length) S.cats = cloneCats();
  tab = 'home'; sheet = null; shown = null; openCat = null; openItem = null; openArc = null; reveal = false;
  try { const sy = window.__sync; if (sy) { if (isPrimary()) { if (sy.resume) sy.resume(); } else if (sy.pause) sy.pause(); } } catch (e) {}
  try { if (window.Android) (window.Android.sync(String(S.wallet), String(todayTotal())),window.Android.cats&&window.Android.cats(JSON.stringify(S.cats.map(function(c){return{id:c.id,name:c.name,bg:c.bg,deep:c.deep}})))); } catch (e) {}
  render();
};
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const money = n => {
  const neg = n < 0; n = Math.abs(Math.round(n * 100) / 100);
  const [i, d] = String(n).split('.');
  return (neg ? '-' : '') + i.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (d ? '.' + d : '');
};
const typed = s => { if (!s) return '0'; const [i, d] = s.split('.'); const a = i.replace(/\B(?=(\d{3})+(?!\d))/g, ','); return d !== undefined ? a + '.' + d : a; };
const num = s => parseFloat(s) || 0;
const dateFmt = ts => new Date(ts).toLocaleDateString('ar-EG', { day: 'numeric', month: 'short' }) + ' · ' + new Date(ts).toLocaleTimeString('ar-EG', { hour: 'numeric', minute: '2-digit' });
const todayTotal = () => { const d = new Date().toDateString(); return S.expenses.filter(e => new Date(e.ts).toDateString() === d).reduce((a, b) => a + b.total, 0); };
const recentNames = k => [...new Set(S.expenses.filter(e => e.kind === k).map(e => e.title))].slice(0, 4);
const savingsTotal = () => S.savings.reduce((a, b) => a + b.amount, 0);
const cnt = n => n === 0 ? 'مفيش مصروفات' : n === 1 ? 'عنصر واحد' : n === 2 ? 'عنصرين' : n <= 10 ? n + ' عناصر' : n + ' عنصر';
const toast = m => { toastMsg = m; clearTimeout(toastTimer); toastTimer = setTimeout(() => { toastMsg = null; render(); }, 1800); };

const keypad = () => `<div class="qa">${[10,20,50,100].map(v => `<button class="chip q" data-act="qa" data-v="${v}">${v}</button>`).join('')}</div><div class="pad">${['1','2','3','4','5','6','7','8','9'].map(k => `<button class="key" data-act="k" data-k="${k}">${k}</button>`).join('')}
  <button class="key fn" data-act="k" data-k=".">.</button><button class="key" data-act="k" data-k="0">0</button><button class="key fn" data-act="k" data-k="del">⌫</button></div>`;
const display = a => `<div class="display ${a ? '' : 'ph'}">${typed(a)}<small>ج.م</small></div>`;

function pressKey(k) {
  let a = sheet.amt || '';
  if (k === 'del') a = a.slice(0, -1);
  else if (k === '.') { if (!a.includes('.')) a = (a || '0') + '.'; }
  else {
    const [i, d] = a.split('.');
    if (d !== undefined && d.length >= 2) return;
    if (d === undefined && i.length >= 9) return;
    a = a === '0' ? k : a + k;
  }
  sheet.amt = a;
}

const homeView = () => {
  const recent = S.expenses.slice(0, 3);
  return `<div class="screen home r${Math.max(2, Math.ceil(S.cats.length / 2))}">
    <div class="hhead"><div class="greet"><button class="avab" data-act="avaOpen" aria-label="صورة الحساب">${avaHtml()}</button><h1>أهلاً${accName() ? ' ' + esc(accName()) : ''}</h1></div><div class="hbtns"><button class="themebtn" data-act="acctOpen" aria-label="الحسابات">${ic('me', 20)}</button><button class="themebtn" data-act="syncOpen" aria-label="مزامنة">${ic('sync', 20)}${syncDot()}</button><button class="themebtn" data-act="theme" aria-label="الوضع">${ic(window.__theme === 'dark' ? 'sun' : 'moon', 20)}</button></div></div>
    <div class="row-top">
      <div class="wallet ${S.wallet < 0 && reveal ? 'neg' : ''}" data-act="walletTap" style="flex:1">
        <img class="wm" src="moto.png" alt="" draggable="false">
        <div class="lbl">الي في المحفظة</div>
        <div class="amt">${reveal ? money(S.wallet) : '*****'}<small>ج.م</small></div>
        <div class="hint">صرفت النهاردة ${reveal ? money(todayTotal()) : '***'} ج.م · دوس مرتين</div>
      </div>
      <button class="plus" data-act="plus" aria-label="إضافة">${ic('plus', 28)}<span>إضافة</span></button>
    </div>
    <div class="sectitle-row"><div class="sectitle">اختار القسم</div><button class="mngbtn" data-act="catsOpen">${ic('edit', 13)} الأقسام</button></div>
    <div class="cats">${S.cats.map(c => `<button class="cat" data-act="cat" data-id="${c.id}"><div class="ic" style="${isDk() ? 'background:linear-gradient(135deg,' + mix(c.deep, '#17213a', 0.5) + ',' + mix(c.deep, '#17213a', 0.7) + ');color:' + mix(c.bg, '#ffffff', 0.2) : 'background:linear-gradient(135deg,' + catLight(c) + ',' + c.bg + ');color:' + catInk(c)}">${ic(c.ic)}</div><div class="cattxt"><b>${esc(c.name)}</b><span>${esc(c.hint === 'جبت ايه؟' ? 'مصروفات البيت' : (c.hint || ''))}</span></div></button>`).join('')}</div>
  </div>`;
};

const expItem = (e, arch) => {
  const aid = arch || '';
  const c = catOf(e.cat);
  const sub = e.items && e.items.length ? e.items.map(i => `${esc(i.label)} ${money(i.amount)}`).join(' + ') : '';
  const open = openItem === e.id;
  return `<div class="item2"><div class="swrap"><div class="swp"><button class="swe" data-act="renOpen" data-id="${e.id}" data-aid="${aid}">${ic('edit', 18)}<span>تعديل</span></button><button class="swd" data-act="delExp" data-id="${e.id}" data-aid="${aid}">${ic('trash', 18)}<span>حذف</span></button></div><div class="item" data-act="togItem" data-id="${e.id}"><div class="dot cd" style="${dotSt(c)}">${ic(c.ic, 20)}</div>
    <div class="t"><b>${esc(e.title)}</b><span>${dateFmt(e.ts)} · ${c.name}${sub ? ' · ' + sub : ''}</span></div>
    <div class="v">-${money(e.total)}</div><i class="chev ${open ? 'up' : ''}">${ic('chev', 16)}</i><button class="del" data-act="delExp" data-id="${e.id}" data-aid="${aid}" aria-label="حذف">${ic('trash', 18)}</button></div></div>
    ${open ? `<div class="det"><div><span>القسم</span><b>${c.name}${e.kind === 'trip' ? ' · مشوار' : e.kind === 'product' ? ' · منتج' : ''}</b></div>
      <div><span>التاريخ</span><b>${dateFmt(e.ts)}</b></div>
      ${e.items && e.items.length ? e.items.map(i => `<div><span>${esc(i.label)}${i.ts ? ' · ' + dateFmt(i.ts) : ''}</span><b>${money(i.amount)} ج.م</b></div>`).join('') : ''}
      <div><span>الإجمالي</span><b>${money(e.total)} ج.م</b></div>
      <button class="renbtn" data-act="renOpen" data-id="${e.id}" data-aid="${aid}">${ic('edit', 15)} تعديل</button>
      <button class="delbtn" data-act="delExp" data-id="${e.id}" data-aid="${aid}">${ic('trash', 15)} ${arch ? 'احذف من الأرشيف' : 'احذف ورجّع الفلوس للمحفظة'}</button></div>` : ''}</div>`;
};

const catGroups = list => S.cats.map(c => {
  const l = list.filter(e => e.cat === c.id); return { id: c.id, c, l, t: l.reduce((a, b) => a + b.total, 0) };
}).filter(g => g.l.length);
const groupCard = (g, key, arch) => { const open = openCat === key;
  return `<div class="card grp"><button class="grph" data-act="togCat" data-id="${key}"><div class="dot cd" style="${dotSt(g.c)}">${ic(g.c.ic, 20)}</div>
    <div class="t"><b>${g.c.name}</b><span>الإجمالي ${money(g.t)} ج.م · ${cnt(g.l.length)}</span></div><i class="chev ${open ? 'up' : ''}">${ic('chev', 16)}</i></button>
    ${open ? `<div class="grpb">${!arch && g.l.length > 1 ? `<button class="mergebtn" data-act="mergeOpen" data-id="${g.id}">${ic('archive', 16)} جمّع في عنصر واحد</button>` : ''}${g.l.map(e => expItem(e, arch)).join('')}</div>` : ''}</div>`; };

const pieCard = () => {
  const gs = S.cats.map(c => ({ id: c.id, c, t: S.expenses.filter(e => e.cat === c.id).reduce((a, b) => a + b.total, 0) })).filter(g => g.t > 0).sort((a, b) => b.t - a.t);
  const tot = gs.reduce((a, b) => a + b.t, 0);
  if (!tot) return '';
  const raw = gs.map(g => g.t / tot * 100), pc = raw.map(v => Math.floor(v));
  let rest = 100 - pc.reduce((a, b) => a + b, 0);
  const ord = raw.map((v, i) => [v - pc[i], i]).sort((a, b) => b[0] - a[0]);
  for (let i = 0; i < rest; i++) pc[ord[i % ord.length][1]]++;
  let acc = 0;
  const gap = gs.length > 1 ? 1.6 : 0;
  const segs = gs.map((g, i) => {
    const len = raw[i] - gap, at = acc; acc += raw[i];
    if (len < 0.4) return '';
    return `<circle cx="60" cy="60" r="45" fill="none" stroke="${g.c.deep}" stroke-width="15" pathLength="100" stroke-dasharray="${len.toFixed(2)} 100" stroke-dashoffset="${(-at).toFixed(2)}" transform="rotate(-90 60 60)"/>`;
  }).join('');
  const pl = i => pc[i] === 0 ? '&lt;1%' : pc[i] + '%';
  return `<div class="card piecard"><div class="pieh"><b>فلوسك راحت فين</b><span>مصروف الشهر · ${cnt(S.expenses.length)}</span></div>
    <div class="piebody"><div class="piewrap"><svg viewBox="0 0 120 120" width="106" height="106">${segs}</svg>
      <div class="piec"><b>${pc[0]}%</b><span>${gs[0].c.name}</span></div></div>
      <div class="pieleg">${gs.map((g, i) => `<div class="pl"><i style="background:${g.c.deep}"></i><b>${g.c.name}</b><span>${money(g.t)}</span><em>${pl(i)}</em></div>`).join('')}</div>
    </div></div>`;
};

const expensesView = () => {
  const total = S.expenses.reduce((a, b) => a + b.total, 0);
  const gs = catGroups(S.expenses);
  return `<div class="screen"><h1>المصروفات</h1>
    <div class="card sumcard"><div class="sub">إجمالي المصروف</div><div class="big">${money(total)} <small class="sub">ج.م</small></div></div>
    ${pieCard()}
    ${gs.length ? gs.map(g => groupCard(g, 'cur-' + g.id, false)).join('') : `<div class="card"><div class="empty">لسه مفيش مصروفات<br>سجّل أول واحد من الرئيسية</div></div>`}
    ${S.archive.length ? `<div class="sectitle" style="margin-top:26px">الأرشيف</div>${S.archive.map(a => { const open = openArc === a.id;
      return `<div class="card grp"><button class="grph" data-act="togArc" data-id="${a.id}"><div class="dot" style="background:#dfe3f3">${ic('archive', 20)}</div>
      <div class="t"><b>أرشيف شهر ${a.label}</b><span>الإجمالي ${money(a.total)} ج.م · ${cnt(a.expenses.length)}</span></div><i class="chev ${open ? 'up' : ''}">${ic('chev', 16)}</i></button><button class="del arcdel" data-act="delArc" data-id="${a.id}" aria-label="حذف الأرشيف">${ic('trash', 18)}</button>
      ${open ? `<div class="grpb">${catGroups(a.expenses).map(g => groupCard(g, a.id + g.id, a.id)).join('')}</div>` : ''}</div>`; }).join('')}` : ''}
  </div>`;
};

const GST = [[0, [229, 72, 77]], [25, [240, 138, 36]], [50, [232, 197, 42]], [75, [140, 198, 63]], [100, [47, 180, 124]]];
const gcol = p => { p = Math.max(0, Math.min(100, p)); for (let i = 1; i < GST.length; i++) { if (p <= GST[i][0]) { const a = GST[i - 1], b = GST[i], t = (p - a[0]) / (b[0] - a[0]); return a[1].map((v, k) => Math.round(v + (b[1][k] - v) * t)); } } return GST[4][1]; };
const gcss = c => 'rgb(' + c.join(',') + ')';
const ggrad = p => { const st = [gcss(GST[0][1]) + ' 0%']; if (p > 0) { GST.forEach(x => { if (x[0] > 0 && x[0] < p) st.push(gcss(x[1]) + ' ' + (x[0] / p * 100).toFixed(1) + '%'); }); st.push(gcss(gcol(p)) + ' 100%'); } else st.push(gcss(GST[0][1]) + ' 100%'); return 'linear-gradient(to left,' + st.join(',') + ')'; };
const goalCard = () => {
  const g = S.goal;
  if (!g || !(g.target > 0)) return `<button class="card goal add" data-act="goalOpen"><div class="gi">${ic('flag', 22)}</div><div class="gt"><b>حدد هدف للتحويشة</b><span>مثلا موتوسيكل جديد</span></div><i class="chev">${ic('chev', 16)}</i></button>`;
  const cur = Math.max(0, savingsTotal() + (S.wallet || 0)), pct = Math.min(100, Math.floor(cur / g.target * 100)), left = Math.max(0, g.target - cur), done = cur >= g.target;
  return `<div class="card goal"><div class="gh"><div class="gi">${ic('flag', 22)}</div><div class="gt"><b>${esc(g.name)}</b><span>${done ? 'وصلت للهدف' : 'التحويشة + المحفظة'}</span></div><div class="gpct" style="color:${gcss(gcol(pct))}">${pct}%</div><button class="gedit" data-act="goalOpen" aria-label="تعديل الهدف">${ic('edit', 16)}</button></div>
    <div class="gbar"><i style="width:${pct}%;background:${ggrad(pct)}"></i></div>
    <div class="gf"><span>${money(cur)} من ${money(g.target)} ج.م</span><span>${done ? 'مبروك' : 'فاضل ' + money(left) + ' ج.م'}</span></div></div>`;
};
const savingsView = () => `<div class="screen"><h1>التحويشة</h1>
  <div class="card sumcard"><div class="sub">إجمالي التحويشة</div><div class="big">${money(savingsTotal())} <small class="sub">ج.م</small></div>
    <div class="acts" style="margin-top:16px"><button class="btn main" data-act="open" data-t="addsav">ضيف للتحويشة</button><button class="btn soft" data-act="withdraw" ${savingsTotal() > 0 ? '' : 'disabled'}>حوّل للمحفظة</button></div></div>
  ${goalCard()}
  ${S.savings.length ? `<div class="card">${S.savings.map(s => `<div class="item"><div class="dot" style="background:#dcf3ec">${ic(s.amount >= 0 ? 'save' : 'undo', 20)}</div>
    <div class="t"><b>${esc(s.note)}</b><span>${dateFmt(s.ts)}</span></div><div class="v ${s.amount >= 0 ? 'pos' : ''}">${s.amount >= 0 ? '+' : ''}${money(s.amount)}</div><button class="del" data-act="delSav" data-id="${s.id}" aria-label="حذف">${ic('trash', 18)}</button></div>`).join('')}</div>` : `<div class="card"><div class="empty">التحويشة فاضية<br>دوس + واختار "قبض جديد"</div></div>`}
</div>`;

const updBanner = () => upd ? `<div class="updbar"><div><b>في تحديث جديد${upd.name ? ' ' + esc(upd.name) : ''}</b><span>${upd.busy ? 'بنزّل التحديث...' : esc(upd.notes || 'داتا مش هتتمسح')}</span></div><button data-act="doUpdate" ${upd.busy ? 'disabled' : ''}>حدّث</button></div>` : '';
const tabs = () => `<div class="tabs">${[['home', 'home', 'الرئيسية'], ['expenses', 'receipt', 'المصروفات'], ['savings', 'save', 'التحويشة']].map(([id, i, l]) => `<button class="tab ${tab === id ? 'on' : ''}" data-act="tab" data-id="${id}"><i>${ic(i, 22)}</i>${l}</button>`).join('')}</div>`;

const sheetHead = (t) => `<div class="grab"></div><div class="shead"><h2>${t}</h2><button class="x" data-act="close">${ic('x', 16)}</button></div>`;

const syncDot = () => { if (!isPrimary()) return ''; const q = window.__sync && window.__sync.state(); return q && q.on ? `<i class="sdot ${q.msg ? 'bad' : ''}"></i>` : ''; };
const syncSheet = () => {
  if (!isPrimary()) return `<div class="sheet">${sheetHead('المزامنة')}<p class="sub" style="font-size:15px;margin:0 4px 16px">المزامنة مربوطة بالحساب الأساسي بس، عشان بيانات حد تاني ما تتلخبطش معاك. حوّل للحساب الأساسي لو عايز تزامن.</p></div>`;
  const q = window.__sync ? window.__sync.state() : { ready: false };
  if (!q.ready) return `<div class="sheet">${sheetHead('المزامنة')}<p class="sub" style="font-size:15px;margin:0 4px 16px">المزامنة مش متاحة في النسخة دي دلوقتي.</p></div>`;
  if (!q.on) return `<div class="sheet">${sheetHead('المزامنة')}
    <p class="sub" style="font-size:15px;margin:0 4px 14px">اربط الموبايل والكمبيوتر بكود واحد. الداتا بتتشفر على جهازك قبل ما تتبعت.</p>
    <div class="acts"><button class="btn main" data-act="syncOn" ${q.busy ? 'disabled' : ''}>شغّل المزامنة من الجهاز ده</button></div>
    <div class="sectitle" style="margin-top:22px">عندك كود من جهاز تاني؟</div>
    <input class="field" id="jc" placeholder="XXXX-XXXX-XXXX-XXXX-XXXX" autocomplete="off" autocapitalize="characters" spellcheck="false" dir="ltr" style="text-align:center;letter-spacing:1px">
    <div class="acts" style="margin-top:12px"><button class="btn soft" data-act="syncJoin" ${q.busy ? 'disabled' : ''}>اربط بالكود</button></div>
    <p class="sub" style="font-size:13px;margin:12px 4px 0">لو ربطت بكود، الداتا اللي على الجهاز ده هتتبدل بالداتا اللي على الكود.</p>
    ${q.msg ? `<p class="sub" style="font-size:14px;margin:10px 4px 0;color:#d9667f">${esc(q.msg)}</p>` : ''}</div>`;
  const st = q.msg ? esc(q.msg) : q.busy ? 'بيزامن...' : q.dirty ? 'في تغييرات مستنية ترفع' : q.last ? 'متزامن · ' + new Date(q.last).toLocaleTimeString('ar-EG', { hour: 'numeric', minute: '2-digit' }) : 'جاهز';
  return `<div class="sheet">${sheetHead('المزامنة')}
    <div class="card sumcard"><div class="sub">الحالة</div><div class="big" style="font-size:20px">${st}</div>${q.detail && q.msg ? `<div class="sub" style="font-size:11px;direction:ltr;margin-top:6px">${esc(q.detail)}</div>` : ''}</div>
    <div class="sectitle" style="margin-top:16px">الكود بتاعك</div>
    <div class="card"><div style="font-family:ui-monospace,Menlo,monospace;direction:ltr;text-align:center;font-size:17px;letter-spacing:1px;padding:6px 0;word-break:break-all">${sheet.show ? q.code : '••••-••••-••••-••••-••••'}</div></div>
    <div class="acts" style="margin-top:12px"><button class="btn soft" data-act="syncShow">${sheet.show ? 'اخفي' : 'اظهر الكود'}</button><button class="btn soft" data-act="syncCopy">انسخ</button></div>
    <p class="sub" style="font-size:13px;margin:12px 4px 0">على الجهاز التاني: افتح المزامنة وحط الكود. احتفظ بنسخة منه، لو ضاع من كل الأجهزة الداتا اللي على النت ماتتفتحش. ما تبعتوش لحد.</p>
    <div class="acts" style="margin-top:14px"><button class="btn soft" data-act="syncNow" ${q.busy ? 'disabled' : ''}>زامن دلوقتي</button><button class="btn soft" data-act="syncOff">افصل</button></div></div>`;
};

const sheetView = () => {
  if (!sheet) return '';
  let body = '';
  if (sheet.type === 'ava') body = `<div class="sheet">${sheetHead('صورة الحساب')}
    <div class="avbig">${avaHtml()}</div>
    <div class="acts"><button class="btn main" data-act="avaPick">${hasPhoto() ? 'غيّر الصورة' : 'اختار صورة من الجوال'}</button></div>
    ${sheet.err ? `<p class="averr">${esc(sheet.err)}</p>` : ''}
    ${hasPhoto() ? `<div class="acts" style="margin-top:10px"><button class="btn soft" data-act="avaClear">شيل الصورة</button></div>` : ''}
    <p class="sub" style="font-size:13px;margin:14px 6px 0">الصورة بتتحفظ على الجهاز بس، وكل حساب له صورته. بعد ما تختارها تقدر تسحبها وتكبّرها قبل الحفظ.</p>
</div>`; else
  if (sheet.type === 'crop') body = `<div class="sheet">${sheetHead('ظبط الصورة')}
    <div class="avp" id="avp"><img id="avi" src="${sheet.src}" alt=""></div>
    <div class="avr"><span class="sub">تكبير</span><input type="range" id="avr" min="1" max="3" step="0.01" value="${sheet.s}"></div>
    <p class="sub" style="font-size:13px;margin:4px 6px 0">اسحب الصورة تحدد مكانها، والمسطرة بتكبّرها وتصغّرها.</p>
    <div class="acts" style="margin-top:14px"><button class="btn soft" data-act="close">إلغاء</button><button class="btn main" data-act="avaSave">حفظ</button></div></div>`; else
  if (sheet.type === 'sync') body = syncSheet(); else
  if (sheet.type === 'plus') {
    body = `<div class="sheet">${sheetHead('إضافة فلوس')}
      <button class="opt" data-act="open" data-t="extra"><div class="ic" style="background:#dcf3ec">${ic('spark', 24)}</div><div><b>رزق زيادة</b><span>تتضاف على الي في المحفظة</span></div></button>
      <button class="opt" data-act="open" data-t="salary"><div class="ic" style="background:#dbe7ff">${ic('cash', 24)}</div><div><b>قبض جديد</b><span>يتحط في المحفظة، والباقي القديم يروح للتحويشة والمصاريف تتأرشف</span></div></button></div>`;
  } else if (['wallet', 'extra', 'salary', 'withdraw', 'addsav'].includes(sheet.type)) {
    const T = { wallet: ['الي في المحفظة', 'حفظ'], extra: ['رزق زيادة', 'أضف للمحفظة'], salary: ['قبض جديد', 'تأكيد القبض'], withdraw: ['حوّل للمحفظة', 'حوّل'], addsav: ['ضيف للتحويشة', 'أضف'] }[sheet.type];
    const ok = sheet.type === 'wallet' ? sheet.amt !== '' : num(sheet.amt) > 0;
    body = `<div class="sheet">${sheetHead(T[0])}${display(sheet.amt)}${keypad()}<div class="acts"><button class="btn main" data-act="commit" ${ok ? '' : 'disabled'}>${T[1]}</button></div></div>`;
  } else if (sheet.type === 'kind') {
    body = `<div class="sheet">${sheetHead('شغل')}${KINDS.map(k => `<button class="opt" data-act="kind" data-id="${k.id}"><div class="ic" style="background:#dbe7ff">${ic(k.ic, 24)}</div><div><b>${k.label}</b><span>${k.sub}</span></div></button>`).join('')}</div>`;
  } else if (sheet.type === 'flow') {
    const c = catOf(sheet.cat), trip = sheet.kind === 'trip';
    const title = sheet.cat === 'work' ? (trip ? 'مشوار' : 'منتج') : c.name;
    const label = trip ? 'اسم المشوار' : (sheet.cat === 'work' ? 'اسم المنتج' : (c.nameLabel === 'العنوان' ? 'جبت ايه؟' : c.nameLabel));
    const pending = trip && sheet.pick && num(sheet.amt) > 0;
    const tot = sheet.items.reduce((a, b) => a + b.amount, 0) + (pending ? num(sheet.amt) : 0);
    const canSave = trip ? (sheet.items.length > 0 || pending) : num(sheet.amt) > 0;
    body = `<div class="sheet full">${sheetHead(title)}<div class="flowtop">
      <input class="field" id="nm" placeholder="${label}" value="${esc(sheet.name)}" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" dir="rtl" enterkeyhint="done">
      <div class="chips quick" id="sug">${sugHtml()}</div>
      ${trip ? `<div class="chips">${TRANSPORT.map(t => `<button class="chip ${sheet.pick === t.id ? 'on' : ''}" data-act="pick" data-id="${t.id}">${ic(t.ic, 18)}<span>${t.id}</span></button>`).join('')}</div>
      ${sheet.items.length ? `<div class="lines">${sheet.items.map((i, ix) => `<div class="ln"><span>${esc(i.label)}</span><span>${money(i.amount)} ج.م<button data-act="rmItem" data-i="${ix}">${ic('x', 14)}</button></span></div>`).join('')}</div>` : ''}` : ''}
      </div>
      ${display(sheet.amt)}${keypad()}
      <div class="acts">${trip ? `<button class="btn ok" data-act="addItem" ${pending ? '' : 'disabled'}>${ic('check', 20)} صح</button>` : ''}
      <button class="btn main" data-act="saveFlow" ${canSave ? '' : 'disabled'}>حفظ${tot > 0 && trip ? ' · ' + money(tot) : ''}</button></div></div>`;
  } else if (sheet.type === 'day') {
    const dk = ts => { const d = new Date(ts); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
    const list = S.expenses.filter(e => dk(e.ts) === sheet.day).sort((x, y) => y.ts - x.ts);
    const tot = list.reduce((q, w) => q + w.total, 0);
    const dd = new Date(sheet.day + 'T12:00:00');
    const ttl = isNaN(dd) ? 'مصاريف اليوم' : 'مصاريف ' + dd.toLocaleDateString('ar-EG', { weekday: 'long', day: 'numeric', month: 'long' });
    body = `<div class="sheet full">${sheetHead(ttl)}
      <div class="card sumcard"><div class="sub">إجمالي اليوم · ${cnt(list.length)}</div><div class="big">${money(tot)} <small>ج.م</small></div></div>
      ${list.length ? `<div class="card" style="overflow:auto;flex:1;min-height:0">${list.map(e => { const c = catOf(e.cat); const sub = e.items && e.items.length ? ' · ' + e.items.map(i => esc(i.label) + ' ' + money(i.amount)).join(' + ') : '';
        return `<div class="item"><div class="dot cd" style="${dotSt(c)}">${ic(c.ic, 20)}</div><div class="t"><b>${esc(e.title)}</b><span>${new Date(e.ts).toLocaleTimeString('ar-EG', { hour: 'numeric', minute: '2-digit' })} · ${c.name}${sub}</span></div><div class="v">-${money(e.total)}</div></div>`; }).join('')}</div>` : '<p class="sub" style="margin:18px 6px">مفيش مصاريف متسجلة في اليوم ده.</p>'}
      <div class="acts" style="margin-top:12px"><button class="btn soft" data-act="close">تمام</button></div></div>`;
  } else if (sheet.type === 'merge') {
    const list = S.expenses.filter(e => e.cat === sheet.cat);
    const sel = list.filter(e => sheet.sel.includes(e.id));
    const tot = sel.reduce((a, b) => a + b.total, 0);
    body = `<div class="sheet full">${sheetHead('جمّع في عنصر واحد')}<div class="flowtop">
      <input class="field" id="nm" placeholder="اسم العنصر الجديد" value="${esc(sheet.name)}" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" dir="rtl" enterkeyhint="done"></div>
      <div class="card" style="max-height:44vh;overflow:auto">${list.map(e => `<div class="item" data-act="mergeTog" data-id="${e.id}"><div class="dot" style="background:${sheet.sel.includes(e.id) ? '#c4e8dc' : 'transparent'};border:1.5px solid #9fb0d6;color:#2f9e7e">${sheet.sel.includes(e.id) ? ic('check', 20) : ''}</div>
        <div class="t"><b>${esc(e.title)}</b><span>${dateFmt(e.ts)}</span></div><div class="v">-${money(e.total)}</div></div>`).join('')}</div>
      <div class="acts" style="margin-top:14px"><button class="btn main" data-act="mergeDo" ${sel.length > 1 && (sheet.name || '').trim() ? '' : 'disabled'}>${sel.length > 1 && !(sheet.name || '').trim() ? 'اكتب الاسم الأول' : 'ادمج'} ${sel.length > 1 && (sheet.name || '').trim() ? cnt(sel.length) + ' · ' + money(tot) + ' ج.م' : ''}</button></div></div>`;
  } else if (sheet.type === 'goal') {
    const ok = (sheet.name || '').trim() && num(sheet.amt) > 0;
    body = `<div class="sheet full">${sheetHead('هدف التحويشة')}<div class="flowtop">
      <input class="field" id="nm" placeholder="اسم الهدف (مثلا موتوسيكل جديد)" value="${esc(sheet.name)}" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" dir="rtl" enterkeyhint="done"></div>
      <div class="sub" style="text-align:center;font-size:13px;margin-top:2px">المبلغ المطلوب</div>
      ${display(sheet.amt)}${keypad()}
      <div class="acts">${S.goal ? '<button class="btn soft" data-act="goalDel">امسح الهدف</button>' : ''}<button class="btn main" data-act="goalSave" ${ok ? '' : 'disabled'}>حفظ الهدف</button></div></div>`;
  } else if (sheet.type === 'rename') {
    const rok = (sheet.name || '').trim() && (!sheet.hasAmt || num(sheet.amt) > 0);
    body = `<div class="sheet ${sheet.hasAmt ? 'full' : ''}">${sheetHead(sheet.hasAmt ? 'تعديل المصروف' : 'غيّر الاسم')}<div class="flowtop">
      <input class="field" id="nm" placeholder="الاسم" value="${esc(sheet.name)}" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" dir="rtl" enterkeyhint="done"></div>
      ${sheet.hasAmt ? display(sheet.amt) + keypad() : ''}
      <div class="acts"><button class="btn main" data-act="renameDo" ${rok ? '' : 'disabled'}>حفظ</button></div></div>`;
  } else if (sheet.type === 'del') {
    let title = '', msg = '';
    if (sheet.kind === 'exp') { const e = S.expenses.find(x => x.id === sheet.id); if (!e) return ''; title = 'حذف المصروف؟'; msg = `"${esc(e.title)}" · ${money(e.total)} ج.م هيرجعوا للمحفظة.`; }
    else if (sheet.kind === 'arcExp') { const a = S.archive.find(x => x.id === sheet.aid); const e = a && a.expenses.find(x => x.id === sheet.id); if (!e) return ''; title = 'حذف من الأرشيف؟'; msg = `"${esc(e.title)}" · ${money(e.total)} ج.م هيتمسح من الأرشيف (المحفظة مش هتتأثر).`; }
    else if (sheet.kind === 'sav') { const v = S.savings.find(x => x.id === sheet.id); if (!v) return ''; title = 'حذف من التحويشة؟'; msg = `"${esc(v.note)}" · ${money(v.amount)} ج.م هيتمسح من سجل التحويشة (المحفظة مش هتتأثر).`; }
    else if (sheet.kind === 'acct') { const a = ACC.list.find(x => x.id === sheet.id); if (!a) return ''; title = 'حذف الحساب؟'; msg = `حساب "${esc(a.name || 'حسابي')}" وكل اللي فيه (محفظة ومصروفات وتحويشة) هيتمسحوا من الجهاز نهائي.`; }
    else { const a = S.archive.find(x => x.id === sheet.id); if (!a) return ''; title = 'حذف الأرشيف كله؟'; msg = `أرشيف شهر ${a.label} (${money(a.total)} ج.م) هيتمسح نهائي.`; }
    body = `<div class="sheet">${sheetHead(title)}<p class="sub" style="font-size:15px;margin:0 4px 16px">${msg}</p>
      <div class="acts"><button class="btn soft" data-act="close">إلغاء</button><button class="btn main" style="background:linear-gradient(135deg,#d9667f,#e08a6e)" data-act="confirmDel">احذف</button></div></div>`;
  }
  else if (sheet.type === 'acct') {
    const cur = ACC.active;
    body = `<div class="sheet">${sheetHead('الحسابات')}
      <p class="sub" style="font-size:14px;margin:0 4px 14px">كل حساب لوحده: محفظته وتحويشته ومصروفاته وأقسامه. التنقل بينهم مش بيضيّع أي بيانات.</p>
      <div class="card">${ACC.list.map(a => `<div class="item">
        <div class="dot" style="background:${a.id === cur ? '#c4e8dc' : '#e9edf7'}">${ic('me', 20)}</div>
        <div class="t" data-act="acctSwitch" data-id="${a.id}"><b>${esc(a.name || 'حسابي')}</b><span>${a.id === cur ? 'الحساب الحالي' : 'دوس للتبديل'}</span></div>
        <button class="del" data-act="acctRen" data-id="${a.id}" aria-label="تعديل">${ic('edit', 18)}</button>
        ${ACC.list.length > 1 ? `<button class="del" data-act="acctDel" data-id="${a.id}" aria-label="حذف">${ic('trash', 18)}</button>` : ''}
      </div>`).join('')}</div>
      <div class="acts" style="margin-top:14px"><button class="btn main" data-act="acctNew">حساب جديد</button></div></div>`;
  } else if (sheet.type === 'acctEdit') {
    const ok = (sheet.name || '').trim();
    body = `<div class="sheet">${sheetHead(sheet.id ? 'اسم الحساب' : 'حساب جديد')}
      <input class="field" id="nm" placeholder="اسم الشخص" value="${esc(sheet.name)}" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" dir="rtl" enterkeyhint="done">
      <p class="sub" style="font-size:13px;margin:0 4px 14px">${sheet.id ? 'الاسم بس اللي هيتغير، البيانات زي ما هي.' : 'هيبدأ فاضي: محفظة صفر وأقسام افتراضية، وتقدر تغيّرها بعدين.'}</p>
      <div class="acts"><button class="btn main" data-act="acctSave" ${ok ? '' : 'disabled'}>حفظ</button></div></div>`;
  } else if (sheet.type === 'cats') {
    body = `<div class="sheet">${sheetHead('الأقسام')}
      <p class="sub" style="font-size:14px;margin:0 4px 14px">تقدر تغيّر اسم أي قسم، تغيّر لونه وشكله، أو تضيف قسم جديد.</p>
      <div class="card">${S.cats.map(c => `<div class="item">
        <div class="dot cd" style="${dotSt(c)}">${ic(c.ic, 20)}</div>
        <div class="t"><b>${esc(c.name)}</b><span>${cnt(S.expenses.filter(e => e.cat === c.id).length)}</span></div>
        <button class="del" data-act="catEdit" data-id="${c.id}" aria-label="تعديل">${ic('edit', 18)}</button>
        ${S.cats.length > 1 ? `<button class="del" data-act="catDel" data-id="${c.id}" aria-label="حذف">${ic('trash', 18)}</button>` : ''}
      </div>`).join('')}</div>
      <div class="acts" style="margin-top:14px"><button class="btn main" data-act="catNew">قسم جديد</button></div></div>`;
  } else if (sheet.type === 'catEdit') {
    const ok = (sheet.name || '').trim();
    body = `<div class="sheet full">${sheetHead(sheet.id ? 'تعديل القسم' : 'قسم جديد')}<div class="flowtop">
      <input class="field" id="nm" placeholder="اسم القسم (مثلا سفر)" value="${esc(sheet.name)}" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" dir="rtl" enterkeyhint="done">
      <div class="sub" style="text-align:center;font-size:13px;margin:2px 0 8px">اللون</div>
      <div class="swatches">${PALETTE.map(pp => `<button class="swc${sheet.bg === pp[0] ? ' on' : ''}" style="background:${pp[0]}" data-act="catCol" data-bg="${pp[0]}" data-deep="${pp[1]}" aria-label="لون"></button>`).join('')}</div>
      <div class="sub" style="text-align:center;font-size:13px;margin:2px 0 8px">الشكل</div>
      <div class="ics">${CAT_ICS.map(n => `<button class="icb${sheet.ic === n ? ' on' : ''}" data-act="catIc" data-ic="${n}" aria-label="${n}">${ic(n, 20)}</button>`).join('')}</div>
      </div>
      <div class="acts"><button class="btn main" data-act="catSave" ${ok ? '' : 'disabled'}>حفظ</button></div></div>`;
  }
  const still = shown === sheet; shown = sheet;
  return `<div class="scrim${still ? ' still' : ''}" data-act="close"></div>${still ? body.replace('class="sheet', 'class="still sheet') : body}`;
};

function render() {
  const app = document.getElementById('app');
  const body = tab === 'home' ? homeView() : tab === 'expenses' ? expensesView() : savingsView();
  const sc = app.querySelector('.screen'); const st = sc ? sc.scrollTop : 0;
  const fa = document.activeElement; const fid = fa && fa.id && /^(INPUT|TEXTAREA)$/.test(fa.tagName) ? fa.id : null; let fs = 0, fe = 0; try { if (fid) { fs = fa.selectionStart; fe = fa.selectionEnd; } } catch (e) {}
  app.innerHTML = body + updBanner() + tabs() + sheetView() + (toastMsg ? `<div class="toast">${esc(toastMsg)}</div>` : '');
  if (sheet && sheet.type === 'crop' && window.__cropApply) window.__cropApply();
  const ns = app.querySelector('.screen'); if (ns && sc) ns.scrollTop = st;
  if (fid) { const nf = document.getElementById(fid); if (nf) { try { nf.focus(); nf.setSelectionRange(fs, fe); } catch (e) {} } }
  if (!sheet) shown = null;
  syncHist();
}

let hd = 0, popping = false;
function syncHist() {
  const want = (tab !== 'home' ? 1 : 0) + (sheet ? 1 : 0);
  while (hd < want) history.pushState({ d: ++hd }, '');
  if (hd > want) { const n = hd - want; hd = want; popping = true; history.go(-n); }
}
window.addEventListener('popstate', () => {
  if (popping) { popping = false; return; }
  hd = Math.max(0, hd - 1);
  if (sheet) sheet = null; else if (tab !== 'home') tab = 'home';
  render();
});

function addExpense(e) { S.expenses.unshift(e); S.wallet = Math.round((S.wallet - e.total) * 100) / 100; save(); }

const fixCaret = t => { try { if (t && t.tagName === 'INPUT' && t.type !== 'number' && t.value.length > 0 && t.selectionStart === 0 && t.selectionEnd === 0) t.setSelectionRange(t.value.length, t.value.length); } catch (e) {} };
document.addEventListener('input', e => {
  if (!/^insert/.test(e.inputType || 'insertText')) return;
  const t = e.target; fixCaret(t); setTimeout(() => fixCaret(t), 0); requestAnimationFrame(() => fixCaret(t));
});
document.addEventListener('compositionupdate', e => { const t = e.target; setTimeout(() => fixCaret(t), 0); });
document.addEventListener('compositionend', e => { const t = e.target; fixCaret(t); setTimeout(() => fixCaret(t), 0); });
document.addEventListener('input', e => {
  if (e.target.id === 'avr' && sheet && sheet.type === 'crop') { sheet.s = parseFloat(e.target.value) || 1; cropApply(); return; }
  if (e.target.id === 'nm' && sheet) {
    sheet.name = e.target.value;
    const sg = document.getElementById('sug'); if (sg) sg.innerHTML = sugHtml();
    const ok = e.target.value.trim().length > 0;
    const m = document.querySelector('[data-act=mergeDo]');
    if (m && sheet.type === 'merge') {
      const list = S.expenses.filter(x => x.cat === sheet.cat && sheet.sel.includes(x.id));
      const tot = list.reduce((q, w) => q + w.total, 0);
      m.disabled = !(ok && list.length > 1);
      m.textContent = ok ? 'ادمج ' + cnt(list.length) + ' · ' + money(tot) + ' ج.م' : 'اكتب الاسم الأول';
    }
    const r = document.querySelector('[data-act=renameDo]');
    if (r) r.disabled = !ok || (sheet.hasAmt && num(sheet.amt) <= 0);
    const gs = document.querySelector('[data-act=goalSave]');
    if (gs) gs.disabled = !ok || num(sheet.amt) <= 0;
    const cs = document.querySelector('[data-act=catSave]');
    if (cs) cs.disabled = !ok;
    const as = document.querySelector('[data-act=acctSave]');
    if (as) as.disabled = !ok;
  }
});

document.addEventListener('focusin', e => { if (e.target && e.target.id === 'nm') { const s = e.target.closest('.sheet'); if (s) s.classList.add('typing'); } });
document.addEventListener('focusout', e => { if (e.target && e.target.id === 'nm') { const s = e.target.closest('.sheet'); if (s) s.classList.remove('typing'); } });
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target && e.target.id === 'nm') { e.preventDefault(); e.target.blur(); } });
(function () {
  let y0 = null, pull = 0, busy = false;
  const bar = document.createElement('div'); bar.id = 'ptr'; bar.textContent = '';
  document.body.appendChild(bar);
  const sc = () => document.querySelector('#app .screen');
  const setBar = (h, t) => { bar.style.height = h + 'px'; bar.style.opacity = h > 8 ? 1 : 0; if (t !== undefined) bar.textContent = t; };
  const doRefresh = () => {
    busy = true; setBar(44, 'بيتحدّث...');
    try { if (window.__drain) window.__drain(); } catch (e) {}
    try { if (window.__sync && window.__sync.state().on) window.__sync.pull(); } catch (e) {}
    try { if (window.Android && window.Android.checkUpdate) window.Android.checkUpdate(); } catch (e) {}
    setTimeout(() => { setBar(0); busy = false; toast('اتحدّث'); render(); }, 1200);
  };
  document.addEventListener('touchstart', e => { const s = sc(); if (busy || sheet || !s || s.scrollTop > 0 || e.touches.length !== 1) { y0 = null; return; } y0 = e.touches[0].clientY; pull = 0; }, { passive: true });
  document.addEventListener('touchmove', e => { if (y0 === null) return; const d = e.touches[0].clientY - y0; if (d <= 0) { pull = 0; setBar(0); return; } pull = Math.min(d, 140); setBar(Math.min(pull * 0.5, 60), pull > 90 ? 'سيب عشان يتحدّث' : 'اسحب لتحت للتحديث'); }, { passive: true });
  document.addEventListener('touchend', () => { if (y0 === null) return; const go = pull > 90; y0 = null; if (go) doRefresh(); else setBar(0); }, { passive: true });
})();
const CROP_P = 240, CROP_C = 400;
const cropGeom = () => { const base = CROP_P / Math.min(sheet.iw, sheet.ih); return { w: sheet.iw * base * sheet.s, h: sheet.ih * base * sheet.s }; };
const cropApply = () => {
  if (!sheet || sheet.type !== 'crop') return;
  const el = document.getElementById('avi'); if (!el) return;
  const g = cropGeom();
  const mx = Math.max(0, (g.w - CROP_P) / 2), my = Math.max(0, (g.h - CROP_P) / 2);
  sheet.dx = Math.max(-mx, Math.min(mx, sheet.dx));
  sheet.dy = Math.max(-my, Math.min(my, sheet.dy));
  el.style.width = g.w + 'px'; el.style.height = g.h + 'px';
  el.style.transform = 'translate(-50%,-50%) translate(' + sheet.dx.toFixed(1) + 'px,' + sheet.dy.toFixed(1) + 'px)';
};
window.__cropApply = cropApply;
const cropData = () => {
  const g = cropGeom(), k = CROP_C / CROP_P;
  const cv = document.createElement('canvas'); cv.width = CROP_C; cv.height = CROP_C;
  const cx = cv.getContext('2d');
  cx.fillStyle = '#ffffff'; cx.fillRect(0, 0, CROP_C, CROP_C);
  const w = g.w * k, h = g.h * k;
  cx.drawImage(sheet.img, CROP_C / 2 + sheet.dx * k - w / 2, CROP_C / 2 + sheet.dy * k - h / 2, w, h);
  return cv.toDataURL('image/jpeg', 0.8);
};
/* ---- photo pick ----
   The file input lives in <body> once and is never re-rendered, so a pick that comes back
   after a render still has a live element with the listener on it. On the phone the page
   asks Android for the photo instead (Android.pickImage), so the WebView file-chooser is
   not in the path at all. If nothing comes back, the sheet says so instead of staying quiet. */
const avfEl = document.createElement('input');
avfEl.type = 'file'; avfEl.accept = 'image/*'; avfEl.id = 'avf'; avfEl.className = 'avf';
document.body.appendChild(avfEl);
let pickWait = false, pickTimer = 0, pickAt = 0;
const pickDone = () => { pickWait = false; clearTimeout(pickTimer); };
const avaErr = m => { pickDone(); if (!m) return; if (sheet && sheet.type === 'ava') { sheet.err = m; render(); } else toast(m); };
const loadCrop = src => {
  if (!src) { avaErr('الصورة ما وصلتش من المعرض. جرّب تاني.'); return; }
  const im = new Image();
  im.onload = () => {
    const w = im.naturalWidth || im.width, h = im.naturalHeight || im.height;
    if (!w || !h) { avaErr('الصورة ما اشتغلتش، جرّب صورة تانية'); return; }
    pickDone();
    sheet = { type: 'crop', src: src, img: im, iw: w, ih: h, s: 1, dx: 0, dy: 0 };
    render();
  };
  im.onerror = () => avaErr('الصورة ما اشتغلتش، جرّب صورة تانية');
  im.src = src;
};
const pickArm = () => { pickWait = true; pickAt = Date.now(); clearTimeout(pickTimer); };
const pickWatch = () => {
  if (!pickWait || Date.now() - pickAt < 500) return;
  clearTimeout(pickTimer);
  pickTimer = setTimeout(() => { if (pickWait) avaErr('الصورة ما رجعتش من المعرض. جرّب تختارها تاني.'); }, 3000);
};
window.addEventListener('focus', pickWatch);
document.addEventListener('visibilitychange', () => { if (!document.hidden) pickWatch(); });
function pickAva() {
  pickArm();
  if (window.Android && window.Android.pickImage) { try { window.Android.pickImage(); return; } catch (err) {} }
  try { avfEl.value = ''; avfEl.click(); } catch (err) { avaErr('ما قدرتش أفتح معرض الصور'); }
}
avfEl.addEventListener('change', () => {
  const f = avfEl.files && avfEl.files[0];
  if (!f) { avaErr('مافيش صورة اتاختارت'); return; }
  try {
    const rd = new FileReader();
    rd.onload = () => loadCrop(rd.result);
    rd.onerror = () => avaErr('ما قدرتش أقرا الصورة');
    rd.readAsDataURL(f);
  } catch (err) { avaErr('ما قدرتش أقرا الصورة'); }
  try { avfEl.value = ''; } catch (err) {}
});
window.__avaNative = d => { pickDone(); loadCrop(d); };
window.__avaNativeErr = m => avaErr(m || '');
(function () {
  let on = false, px = 0, py = 0, dx0 = 0, dy0 = 0;
  const hit = e => (e.target && e.target.closest && e.target.closest('#avp')) || null;
  document.addEventListener('pointerdown', e => {
    if (!sheet || sheet.type !== 'crop' || !hit(e)) return;
    on = true; px = e.clientX; py = e.clientY; dx0 = sheet.dx; dy0 = sheet.dy;
    if (e.cancelable) { try { e.preventDefault(); } catch (err) {} }
  }, { passive: false });
  document.addEventListener('pointermove', e => {
    if (!on || !sheet || sheet.type !== 'crop') return;
    sheet.dx = dx0 + (e.clientX - px); sheet.dy = dy0 + (e.clientY - py); cropApply();
  }, { passive: true });
  const end = () => { on = false; };
  document.addEventListener('pointerup', end, { passive: true });
  document.addEventListener('pointercancel', end, { passive: true });
})();
(function () {
  const W = 150;
  let sx = 0, sy = 0, row = null, sw = false, off = 0, px = 0, openRow = null, kill = null, kx = 0, ky = 0;
  const live = r => !!(r && r.isConnected);
  const setT = (r, v, anim) => { r.style.transition = anim ? 'transform .18s ease-out' : 'none'; r.style.transform = v ? 'translateX(' + Math.round(v) + 'px)' : ''; };
  const shut = r => { if (!r) return; setT(r, 0, true); if (r.parentNode) r.parentNode.classList.remove('rev'); if (openRow === r) openRow = null; };
  const open = r => { if (openRow && openRow !== r) shut(openRow); setT(r, W, true); if (r.parentNode) r.parentNode.classList.add('rev'); openRow = r; };
  document.addEventListener('touchstart', e => {
    if (openRow && !live(openRow)) openRow = null;
    const it = e.target.closest ? e.target.closest('.swrap > .item') : null;
    if (openRow && it !== openRow && !(e.target.closest && e.target.closest('.swp'))) shut(openRow);
    if (!it || e.touches.length !== 1) { row = null; return; }
    row = it; sx = e.touches[0].clientX; sy = e.touches[0].clientY; sw = false; off = openRow === it ? W : 0; px = off;
  }, { passive: true });
  document.addEventListener('touchmove', e => {
    if (!row) return;
    if (!live(row) || e.touches.length !== 1) { shut(row); row = null; sw = false; return; }
    const dx = e.touches[0].clientX - sx, dy = e.touches[0].clientY - sy;
    if (!sw) {
      if (Math.abs(dx) < 8) { if (Math.abs(dy) > 12) { row = null; } return; }
      if (Math.abs(dy) > 10 && Math.abs(dy) >= Math.abs(dx)) { row = null; return; }
      sw = true;
      if (openRow && openRow !== row) shut(openRow);
      if (row.parentNode) row.parentNode.classList.add('rev');
    }
    const v = off + dx;
    px = v < 0 ? v * 0.3 : (v > W ? W + (v - W) * 0.2 : v);
    setT(row, px, false);
  }, { passive: true });
  document.addEventListener('touchend', e => {
    if (!row) return;
    if (sw) {
      const r = row;
      if (e.cancelable) { try { e.preventDefault(); } catch (err) {} }
      if (px > W * 0.4) open(r); else shut(r);
      kill = r; kx = e.changedTouches && e.changedTouches[0] ? e.changedTouches[0].clientX : -999; ky = e.changedTouches && e.changedTouches[0] ? e.changedTouches[0].clientY : -999;
      setTimeout(() => { if (kill === r) kill = null; }, 350);
    }
    row = null; sw = false;
  });
  document.addEventListener('touchcancel', () => { if (row) { if (sw) shut(row); row = null; sw = false; } }, { passive: true });
  document.addEventListener('click', ev => {
    if (kill && kill.contains(ev.target) && Math.abs(ev.clientX - kx) < 24 && Math.abs(ev.clientY - ky) < 24) { kill = null; ev.stopPropagation(); ev.preventDefault(); return; }
    const it = ev.target.closest ? ev.target.closest('.swrap > .item') : null;
    if (it && it === openRow) { shut(openRow); ev.stopPropagation(); ev.preventDefault(); }
  }, true);
})();
document.addEventListener('click', ev => {
  const el = ev.target.closest('[data-act]'); if (!el) return;
  const a = el.dataset.act, d = el.dataset;
  if (a === 'theme') {
    const dk = window.__theme !== 'dark'; window.__theme = dk ? 'dark' : 'light';
    try { localStorage.setItem('masrofi.theme', window.__theme); } catch (e) {}
    let l = document.getElementById('darkcss');
    if (dk && !l) { l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'dark.css'; l.id = 'darkcss'; document.head.appendChild(l); }
    if (!dk && l) l.remove();
    const m = document.querySelector('meta[name=theme-color]'); if (m) m.content = dk ? '#0f1626' : '#e9eefc';
    try { if (window.Android && window.Android.theme) window.Android.theme(window.__theme); } catch (e) {}
  }
  else if (a === 'syncOpen') sheet = { type: 'sync', show: false };
  else if (a === 'syncOn') { window.__sync.enable().then(() => { sheet && (sheet.show = true); render(); }); }
  else if (a === 'syncJoin') { const v = (document.getElementById('jc') || {}).value; window.__sync.join(v).then(r => { if (r) { sheet = null; toast('اتربط واتحملت الداتا'); } render(); }); return; }
  else if (a === 'syncShow') sheet.show = !sheet.show;
  else if (a === 'syncCopy') { const c = window.__sync.state().code; try { navigator.clipboard.writeText(c).then(() => { toast('اتنسخ'); }, () => { sheet.show = true; render(); }); } catch (e) { sheet.show = true; } }
  else if (a === 'syncNow') { window.__sync.pull(); }
  else if (a === 'syncOff') { window.__sync.off(); }
  else if (a === 'mergeOpen') sheet = { type: 'merge', cat: d.id, name: '', sel: S.expenses.filter(e => e.cat === d.id).map(e => e.id) };
  else if (a === 'mergeTog') { const i = sheet.sel.indexOf(d.id); if (i > -1) sheet.sel.splice(i, 1); else sheet.sel.push(d.id); }
  else if (a === 'mergeDo') {
    const pick = S.expenses.filter(e => e.cat === sheet.cat && sheet.sel.includes(e.id));
    if (pick.length < 2 || !(sheet.name || '').trim()) return;
    const items = []; pick.forEach(e => { if (e.items && e.items.length) e.items.forEach(i => items.push({ label: i.label, amount: i.amount, ts: i.ts || e.ts })); else items.push({ label: e.title, amount: e.total, ts: e.ts }); });
    const total = Math.round(pick.reduce((a, b) => a + b.total, 0) * 100) / 100;
    const kinds = [...new Set(pick.map(e => e.kind))];
    const title = (sheet.name || '').trim() || pick[0].title;
    const first = S.expenses.findIndex(e => sheet.sel.includes(e.id) && e.cat === sheet.cat);
    const merged = { id: uid(), cat: sheet.cat, kind: kinds.length === 1 ? kinds[0] : 'simple', title, items, total, ts: Math.max(...pick.map(e => e.ts)) };
    S.expenses = S.expenses.filter(e => !pick.includes(e));
    S.expenses.splice(Math.min(first, S.expenses.length), 0, merged);
    openItem = merged.id; save(); sheet = null; toast('اتجمّعوا');
  }
  else if (a === 'renOpen') {
    const list = d.aid ? ((S.archive.find(x => x.id === d.aid) || {}).expenses || []) : S.expenses;
    const e = list.find(x => x.id === d.id); if (!e) return;
    const ha = !d.aid && !(e.items && e.items.length);
    sheet = { type: 'rename', id: d.id, aid: d.aid || '', name: e.title, hasAmt: ha, amt: ha ? String(e.total) : '' };
  }
  else if (a === 'renameDo') {
    const nm = (sheet.name || '').trim(); if (!nm) return;
    const list = sheet.aid ? ((S.archive.find(x => x.id === sheet.aid) || {}).expenses || []) : S.expenses;
    const e = list.find(x => x.id === sheet.id);
    if (e) { e.title = nm; if (sheet.hasAmt && num(sheet.amt) > 0 && num(sheet.amt) !== e.total) { const nt = Math.round(num(sheet.amt) * 100) / 100; S.wallet = Math.round((S.wallet + e.total - nt) * 100) / 100; e.total = nt; } save(); toast('اتعدّل'); }
    sheet = null;
  }
  else if (a === 'goalOpen') sheet = { type: 'goal', name: S.goal ? S.goal.name : '', amt: S.goal ? String(S.goal.target) : '' };
  else if (a === 'goalSave') { const nm = (sheet.name || '').trim(), t = num(sheet.amt); if (!nm || t <= 0) return; S.goal = { name: nm, target: t }; save(); sheet = null; toast('اتحفظ الهدف'); }
  else if (a === 'goalDel') { delete S.goal; save(); sheet = null; toast('اتمسح الهدف'); }
  else if (a === 'doUpdate') { if (upd && window.Android && window.Android.installUpdate) { upd.busy = true; window.Android.installUpdate(); } }
  else if (a === 'tab') { tab = d.id; sheet = null; }
  else if (a === 'plus') sheet = { type: 'plus' };
  else if (a === 'open') sheet = { type: d.t, amt: '' };
  else if (a === 'editWallet') sheet = { type: 'wallet', amt: S.wallet ? String(S.wallet) : '' };
  else if (a === 'withdraw') sheet = { type: 'withdraw', amt: '' };
  else if (a === 'close') { if (el.classList.contains('scrim') && sheet && sheet.type === 'flow' && (sheet.items.length || sheet.amt)) return; sheet = null; }
  else if (a === 'togCat') openCat = openCat === d.id ? null : d.id;
  else if (a === 'togArc') openArc = openArc === d.id ? null : d.id;
  else if (a === 'togItem') openItem = openItem === d.id ? null : d.id;
  else if (a === 'walletTap') { const n = Date.now(); if (n - lastTap < 400) { reveal = !reveal; lastTap = 0; } else { lastTap = n; return; } }
  else if (a === 'k') pressKey(d.k);
  else if (a === 'qa') sheet.amt = d.v;
  else if (a === 'cat') {
    if (d.id === 'work') sheet = { type: 'kind' };
    else sheet = { type: 'flow', cat: d.id, kind: 'simple', name: '', items: [], pick: null, amt: '' };
  }
  else if (a === 'kind') sheet = { type: 'flow', cat: 'work', kind: d.id, name: '', items: [], pick: null, amt: '' };
  else if (a === 'qname') sheet.name = d.n;
  else if (a === 'pick') sheet.pick = sheet.pick === d.id ? null : d.id;
  else if (a === 'addItem') { sheet.items.push({ label: sheet.pick, amount: num(sheet.amt) }); sheet.amt = ''; }
  else if (a === 'rmItem') sheet.items.splice(+d.i, 1);
  else if (a === 'saveFlow') {
    const f = sheet; const items = f.items.slice();
    if (f.kind === 'trip' && f.pick && num(f.amt) > 0) items.push({ label: f.pick, amount: num(f.amt) });
    const total = f.kind === 'trip' ? items.reduce((x, y) => x + y.amount, 0) : num(f.amt);
    if (total <= 0) return;
    const title = (f.name || '').trim() || (f.kind === 'trip' ? 'مشوار' : f.kind === 'product' ? 'منتج' : catOf(f.cat).name);
    addExpense({ id: uid(), cat: f.cat, kind: f.kind, title, items: f.kind === 'trip' ? items : [], total, ts: Date.now() });
    sheet = null; tab = 'home'; toast('اتحفظ');
  }
  else if (a === 'commit') {
    const v = num(sheet.amt);
    if (sheet.type === 'wallet') S.wallet = v;
    else if (sheet.type === 'extra') { S.wallet = Math.round((S.wallet + v) * 100) / 100; toast('اتضافت للمحفظة'); }
    else if (sheet.type === 'salary') {
      const now = new Date(), left = Math.max(0, S.wallet);
      if (left > 0) S.savings.unshift({ id: uid(), amount: left, note: 'الباقي من المحفظة', ts: Date.now() });
      if (S.expenses.length) { S.archive.unshift({ id: uid(), label: (now.getMonth() + 1) + '/' + now.getFullYear(), ts: Date.now(), expenses: S.expenses, total: S.expenses.reduce((a, b) => a + b.total, 0) }); S.expenses = []; }
      S.wallet = v; openCat = null; openItem = null;
      toast(left > 0 ? 'الباقي راح للتحويشة والقبض في المحفظة' : 'القبض اتحط في المحفظة');
    }
    else if (sheet.type === 'addsav') { S.savings.unshift({ id: uid(), amount: v, note: 'إضافة للتحويشة', ts: Date.now() }); toast('اتضافت للتحويشة'); }
    else if (sheet.type === 'withdraw') {
      const m = Math.min(v, savingsTotal());
      S.savings.unshift({ id: uid(), amount: -m, note: 'تحويل للمحفظة', ts: Date.now() });
      S.wallet = Math.round((S.wallet + m) * 100) / 100; toast('اتحولت للمحفظة');
    }
    save(); sheet = null;
  }
  else if (a === 'avaOpen') sheet = { type: 'ava' };
  else if (a === 'avaPick') { pickAva(); }
  else if (a === 'avaClear') { const ac = ACC.list.find(x => x.id === ACC.active); if (ac && ac.av) { delete ac.av; saveAcc(); } sheet = null; toast('اتشالت الصورة'); }
  else if (a === 'avaSave') {
    let url = '';
    try { url = cropData(); } catch (err) { sheet.err = 'القص ما اشتغلش، جرّب تختار الصورة تاني'; render(); return; }
    const ac = ACC.list.find(x => x.id === ACC.active);
    if (ac) { const prev = ac.av; ac.av = url;
      try { localStorage.setItem(AKEY, JSON.stringify(ACC)); } catch (err) { if (prev) ac.av = prev; else delete ac.av; sheet = null; toast('المساحة مليانة، جرّب صورة تانية'); return; } }
    sheet = null; toast('اتحفظت الصورة');
  }
  else if (a === 'acctOpen') sheet = { type: 'acct' };
  else if (a === 'acctNew') sheet = { type: 'acctEdit', id: '', name: '' };
  else if (a === 'acctRen') { const x = ACC.list.find(y => y.id === d.id); sheet = { type: 'acctEdit', id: d.id, name: x ? x.name : '' }; }
  else if (a === 'acctSave') {
    const nm = (sheet.name || '').trim(); if (!nm) return;
    if (sheet.id) { const x = ACC.list.find(y => y.id === sheet.id); if (x) x.name = nm; saveAcc(); sheet = null; toast('اتحفظ الاسم'); }
    else { const id = 'a' + uid(); ACC.list.push({ id, name: nm }); saveAcc(); switchTo(id); toast('اتعمل حساب جديد'); }
  }
  else if (a === 'acctSwitch') { if (d.id !== ACC.active) { const nm = accName(d.id); switchTo(d.id); toast(nm ? 'اتحوّل لـ ' + nm : 'اتحوّل للحساب'); } else sheet = null; }
  else if (a === 'acctDel') sheet = { type: 'del', kind: 'acct', id: d.id };
  else if (a === 'catsOpen') sheet = { type: 'cats' };
  else if (a === 'catNew') { const used = S.cats.map(c => c.bg); const pp = PALETTE.find(x => used.indexOf(x[0]) < 0) || PALETTE[S.cats.length % PALETTE.length]; sheet = { type: 'catEdit', id: '', name: '', bg: pp[0], deep: pp[1], ic: 'box' }; }
  else if (a === 'catEdit') { const c = catOf(d.id); sheet = { type: 'catEdit', id: c.id, name: c.name, bg: c.bg, deep: c.deep, ic: c.ic }; }
  else if (a === 'catCol') { sheet.bg = d.bg; sheet.deep = d.deep; }
  else if (a === 'catIc') sheet.ic = d.ic;
  else if (a === 'catSave') {
    const nm = (sheet.name || '').trim(); if (!nm) return;
    if (sheet.id) { const c = S.cats.find(x => x.id === sheet.id); if (c) { c.name = nm; c.bg = sheet.bg; c.deep = sheet.deep; c.ic = sheet.ic; } }
    else S.cats.push({ id: 'c' + uid(), name: nm, ic: sheet.ic, bg: sheet.bg, deep: sheet.deep, hint: '', nameLabel: 'جبت إيه؟' });
    save(); sheet = null; toast('اتحفظ');
  }
  else if (a === 'catDel') {
    const used = S.expenses.some(e => e.cat === d.id) || S.archive.some(x => x.expenses.some(e => e.cat === d.id));
    if (used) { toast('فيه مصروفات في القسم ده'); return; }
    if (S.cats.length <= 1) { toast('لازم قسم واحد على الأقل'); return; }
    S.cats = S.cats.filter(c => c.id !== d.id); save(); toast('اتمسح القسم');
  }
  else if (a === 'delExp') sheet = { type: 'del', kind: d.aid ? 'arcExp' : 'exp', id: d.id, aid: d.aid };
  else if (a === 'delSav') sheet = { type: 'del', kind: 'sav', id: d.id };
  else if (a === 'delArc') sheet = { type: 'del', kind: 'arc', id: d.id };
  else if (a === 'confirmDel') {
    const k = sheet.kind;
    if (k === 'exp') { const i = S.expenses.findIndex(x => x.id === sheet.id); if (i > -1) { S.wallet = Math.round((S.wallet + S.expenses[i].total) * 100) / 100; S.expenses.splice(i, 1); } }
    else if (k === 'arcExp') { const a = S.archive.find(x => x.id === sheet.aid); if (a) { a.expenses = a.expenses.filter(x => x.id !== sheet.id); a.total = a.expenses.reduce((p, q) => p + q.total, 0); if (!a.expenses.length) S.archive = S.archive.filter(x => x.id !== a.id); } }
    else if (k === 'sav') S.savings = S.savings.filter(x => x.id !== sheet.id);
    else if (k === 'acct') {
      ACC.list = ACC.list.filter(x => x.id !== sheet.id);
      try { localStorage.removeItem(DKEY(sheet.id)); } catch (e) {}
      if (ACC.active === sheet.id) { switchTo(ACC.list[0].id); return; }
      saveAcc();
    }
    else if (k === 'arc') S.archive = S.archive.filter(x => x.id !== sheet.id);
    save(); sheet = null; toast('اتحذف');
  }
  render();
});
if ('serviceWorker' in navigator && location.protocol.startsWith('http')) { /* kept simple: no offline cache */ }
window.__day = () => { try { if (window.Android && window.Android.pendingDay) { const d = window.Android.pendingDay(); if (d) { sheet = { type: 'day', day: d }; tab = 'expenses'; render(); } } } catch (e) {} };
window.__app = { get: () => S, set: v => { S = v; if (!S.archive) S.archive = []; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} render(); }, render: () => render() };
window.__drain = () => { try { const q = JSON.parse(window.Android.drain() || '[]'); if (!q.length) return; q.forEach(e => { S.expenses.unshift({ id: uid(), cat: e.cat, kind: e.kind, title: e.title, items: [], total: e.total, ts: e.ts }); S.wallet = Math.round((S.wallet - e.total) * 100) / 100; }); save(); render(); } catch (err) {} };
window.__afterPull = () => { try { if (window.Android) (window.Android.sync(String(S.wallet), String(todayTotal())),window.Android.cats&&window.Android.cats(JSON.stringify(S.cats.map(function(c){return{id:c.id,name:c.name,bg:c.bg,deep:c.deep}})))); } catch (e) {} };
window.__update = o => { upd = { name: o.versionName, notes: o.notes, busy: false }; render(); };
window.__updState = () => { if (upd) { upd.busy = false; render(); } };
if (window.Android) { window.__drain(); try { window.Android.theme(window.__theme || 'light'); } catch (e) {} try { const u = window.Android.updateInfo(); if (u) window.__update(JSON.parse(u)); } catch (e) {} }
render();
window.__day();
try { if (window.Android) (window.Android.sync(String(S.wallet), String(todayTotal())),window.Android.cats&&window.Android.cats(JSON.stringify(S.cats.map(function(c){return{id:c.id,name:c.name,bg:c.bg,deep:c.deep}})))); } catch (e) {}
})();
