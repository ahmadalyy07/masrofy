(function () {
  var CFG = { project: 'wallet-sync-17068', apiKey: 'AIzaSyD_6xvSSN0fLosm1BxckchepGQWbNgJn8k' };
  var LS = 'wallet.sync', BK = 'wallet.syncbackup';
  var ALPHA = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  var enc = new TextEncoder(), dec = new TextDecoder();
  var st = { code: '', upd: '', dirty: false, lt: 0, last: 0 }, seq = 0, again = false;
  try { var raw = JSON.parse(localStorage.getItem(LS)); if (raw && raw.code) st = Object.assign(st, raw); } catch (e) {}
  var info = { msg: '', busy: false, detail: '' };
  var paused = false;
  var keyCache = null, idCache = null, pushTimer = null, running = false;
  var saveSt = function () { try { localStorage.setItem(LS, JSON.stringify(st)); } catch (e) {} };
  var ui = function () { try { var ae = document.activeElement; if (ae && /^(INPUT|TEXTAREA)$/.test(ae.tagName)) return; window.__app && window.__app.render(); } catch (e) {} };
  var norm = function (c) { return String(c || '').toUpperCase().replace(/[^A-Z2-9]/g, ''); };
  var fmt = function (c) { return c.replace(/(.{4})(?=.)/g, '$1-'); };
  var b64 = function (u) { var s = '', i; for (i = 0; i < u.length; i += 8192) s += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); return btoa(s); };
  var unb64 = function (s) { var b = atob(s), u = new Uint8Array(b.length), i; for (i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; };
  var hex = function (buf) { return Array.prototype.map.call(new Uint8Array(buf), function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); };
  var hs = function (o) { var s = JSON.stringify(o), h = 5381, i; for (i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return s.length + ':' + h; };
  var ok = function () { return !!(window.crypto && crypto.subtle) && CFG.project.indexOf('__') !== 0; };

  async function derive(code) {
    var c = norm(code);
    idCache = hex(await crypto.subtle.digest('SHA-256', enc.encode('wallet-id:' + c)));
    var km = await crypto.subtle.importKey('raw', enc.encode(c), 'PBKDF2', false, ['deriveKey']);
    keyCache = await crypto.subtle.deriveKey({ name: 'PBKDF2', salt: enc.encode('wallet-sync-v1'), iterations: 120000, hash: 'SHA-256' }, km, { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
  }
  async function ensureKey() { if (!keyCache) await derive(st.code); }
  async function encrypt(obj) {
    var iv = crypto.getRandomValues(new Uint8Array(12));
    var ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv: iv }, keyCache, enc.encode(JSON.stringify(obj))));
    var out = new Uint8Array(12 + ct.length); out.set(iv, 0); out.set(ct, 12); return b64(out);
  }
  async function decrypt(s) {
    var u = unb64(s);
    var pt = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: u.subarray(0, 12) }, keyCache, u.subarray(12));
    return JSON.parse(dec.decode(pt));
  }
  var url = function (q) { return 'https://firestore.googleapis.com/v1/projects/' + CFG.project + '/databases/(default)/documents/sync/' + idCache + '?key=' + CFG.apiKey + (q || ''); };

  async function getRemote() {
    var r = await fetch(url());
    if (r.status === 404) return null;
    if (!r.ok) throw new Error('http' + r.status);
    var j = await r.json(), f = j.fields || {};
    return { updateTime: j.updateTime, data: f.data && f.data.stringValue, rev: f.rev && +f.rev.integerValue };
  }
  async function putRemote() {
    var S = window.__app.get();
    var mySeq = seq, myH = hs(S);
    var body = { fields: { rev: { integerValue: String((st.rev || 0) + 1) }, ts: { integerValue: String(Date.now()) }, data: { stringValue: await encrypt({ s: S, t: st.lt || Date.now() }) } } };
    var q = st.upd ? '&currentDocument.updateTime=' + encodeURIComponent(st.upd) : '&currentDocument.exists=false';
    var r = await fetch(url(q), { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    if (r.status === 409 || r.status === 412) return 'conflict';
    if (r.status === 400) { var tx = ''; try { tx = await r.text(); } catch (e) {} if (/FAILED_PRECONDITION|ALREADY_EXISTS|precondition/i.test(tx)) return 'conflict'; throw new Error('http400 ' + tx.slice(0, 80)); }
    if (!r.ok) throw new Error('http' + r.status);
    var j = await r.json();
    st.upd = j.updateTime; st.rev = (st.rev || 0) + 1; st.last = Date.now();
    if (mySeq === seq) { st.dirty = false; st.h = myH; } else again = true;
    saveSt();
    return 'ok';
  }
  function adopt(R) {
    try { localStorage.setItem(BK, JSON.stringify({ at: Date.now(), s: window.__app.get() })); } catch (e) {}
    window.__app.set(R.s);
    st.h = hs(window.__app.get());
    try { window.__afterPull && window.__afterPull(); } catch (e) {}
  }

  async function cycle(force) {
    if (!st.code || !ok() || paused) return;
    if (running) { again = true; return; }
    running = true; info.busy = true;
    try {
      await ensureKey();
      if (!st.dirty) {
        var cur = hs(window.__app.get());
        if (st.h !== cur) { st.dirty = true; seq++; st.lt = Date.now(); saveSt(); }
      }
      var rem = await getRemote();
      if (!rem) { st.upd = ''; var r0 = await putRemote(); info.msg = r0 === 'ok' ? '' : 'تعارض، هحاول تاني'; }
      else if (rem.updateTime !== st.upd) {
        var R = await decrypt(rem.data);
        if (!st.dirty || R.t > (st.lt || 0)) {
          if (!st.dirty || R.t > (st.lt || 0)) { adopt(R); st.dirty = false; st.lt = R.t; }
          st.upd = rem.updateTime; st.rev = rem.rev || 0; st.last = Date.now(); saveSt();
        } else {
          st.upd = rem.updateTime; st.rev = rem.rev || 0; saveSt();
          await putRemote();
        }
        info.msg = '';
      } else if (st.dirty || force) {
        var r1 = await putRemote();
        if (r1 === 'conflict') { st.upd = ''; saveSt(); running = false; info.busy = false; return cycle(); }
        info.msg = '';
      } else { st.last = Date.now(); saveSt(); info.msg = ''; }
    } catch (e) {
      var em = String(e && (e.name + ' ' + e.message));
      info.detail = em.slice(0, 120);
      info.msg = /OperationError|decrypt/i.test(em) ? 'الكود مش مطابق' : /http(401|403)/.test(em) ? 'السيرفر رفض الطلب (' + em.slice(0, 40) + ')' : 'مفيش نت أو فيه مشكلة، هحاول تاني';
      if (!/OperationError|decrypt/i.test(em)) again = false;
    }
    running = false; info.busy = false; ui();
    if (again && !info.msg) { again = false; setTimeout(function () { cycle(); }, 300); }
  }

  var api = {
    available: function () { return ok(); },
    state: function () { return { on: !!st.code, paused: paused, code: st.code ? fmt(st.code) : '', last: st.last, msg: info.msg, detail: info.detail, busy: info.busy, ready: ok(), dirty: st.dirty }; },
    changed: function () {
      if (!st.code || paused) return;
      st.dirty = true; seq++; st.lt = Date.now(); saveSt();
      clearTimeout(pushTimer); pushTimer = setTimeout(function () { cycle(); }, 1500);
    },
    pull: function () { return cycle(); },
    pause: function () { paused = true; },
    resume: function () { if (!paused) return; paused = false; cycle(); },
    enable: async function () {
      if (!ok()) { info.msg = 'المزامنة مش متاحة دلوقتي'; ui(); return; }
      var a = crypto.getRandomValues(new Uint8Array(20)), c = '', i;
      for (i = 0; i < 20; i++) c += ALPHA[a[i] % 32];
      seq++; st = { code: c, upd: '', dirty: true, lt: Date.now(), last: 0, rev: 0 }; keyCache = null; saveSt(); ui();
      await cycle(true);
    },
    join: async function (code) {
      var c = norm(code);
      if (c.length !== 20) { info.msg = 'الكود لازم يكون ٢٠ حرف'; ui(); return false; }
      if (!ok()) { info.msg = 'المزامنة مش متاحة دلوقتي'; ui(); return false; }
      info.busy = true; info.msg = ''; ui();
      try {
        await derive(c);
        var rem = await getRemote();
        if (!rem) { info.busy = false; info.msg = 'الكود غلط أو لسه مفيش داتا عليه'; ui(); return false; }
        var R = await decrypt(rem.data);
        st = { code: c, upd: rem.updateTime, dirty: false, lt: R.t, last: Date.now(), rev: rem.rev || 0 }; saveSt();
        adopt(R); saveSt();
        info.busy = false; info.msg = ''; ui(); return true;
      } catch (e) { keyCache = null; info.busy = false; info.msg = 'الكود غلط أو مفيش نت'; ui(); return false; }
    },
    off: function () { st = { code: '', upd: '', dirty: false, lt: 0, last: 0 }; keyCache = null; saveSt(); info.msg = ''; ui(); }
  };
  window.__sync = api;
  if (st.code) { setTimeout(function () { cycle(); }, 800); }
  document.addEventListener('visibilitychange', function () { if (!document.hidden) cycle(); });
  window.addEventListener('online', function () { cycle(); });
  setInterval(function () { if (!document.hidden) cycle(); }, 45000);
})();
