import json, base64, gzip, glob, os, re
def _apply_payload():
    fs = glob.glob('*payload_*.b64')
    if not fs: return
    fs.sort(key=lambda p: int(re.search(r'payload_(\d+)', os.path.basename(p)).group(1)))
    b64 = ''.join(open(p, encoding='utf-8').read().strip() for p in fs)
    data = json.loads(gzip.decompress(base64.b64decode(b64)).decode('utf-8'))
    for path, c in data.items():
        d = os.path.dirname(path)
        if d and not os.path.isdir(d): os.makedirs(d, exist_ok=True)
        open(path, 'wb').write(base64.b64decode(c))
    print('payload applied', len(data))
_apply_payload()

# coarse visible grain on the light page (base lifted so the page still reads #E8EAEC under the grain)
_svg = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.62' numOctaves='3' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='220' height='220' filter='url(%23n)' opacity='0.62'/></svg>\")"
open('web/style.css','a').write("\nhtml,body{background:#EEF0F2}\nbody::before{background-image:%s;background-size:220px 220px;opacity:.34;mix-blend-mode:multiply}\n" % _svg)

# ---- Stash widget skin (black, same language as the home card) ----
def _wx(p, xml):
    open('android/res/drawable/' + p + '.xml', 'w').write('<?xml version="1.0" encoding="utf-8"?>' + xml)
_SH = '<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="%s"/><corners android:radius="%s"/><stroke android:width="1dp" android:color="#22FFFFFF"/></shape>'
for _n in ['w_glass_panel', 'w_glass_panel_dark']: _wx(_n, _SH % ('#ff0B0C0D', '22dp'))
for _n in ['w_glass_card', 'w_glass_card_dark']: _wx(_n, _SH % ('#ff141719', '14dp'))
for _n in ['w_glass_key', 'w_glass_key_dark']: _wx(_n, _SH % ('#ff1C2023', '12dp'))
for _n in ['w_catp', 'w_catpd']: _wx(_n, '<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#ff1C2023"/><corners android:radius="10dp"/></shape>')
for _n in ['w_card', 'w_card_dark']: _wx(_n, _SH % ('#ff0B0C0D', '24dp'))
for _n in ['w_plus', 'w_plus_dark']: _wx(_n, '<shape xmlns:android="http://schemas.android.com/apk/res/android"><solid android:color="#ff1C2023"/><corners android:radius="18dp"/></shape>')
_kj = 'android/src/com/masrofi/app/KeypadWidget.java'
_js = open(_kj).read().replace('0xFF1F1C18', '0xFFFFFFFF').replace('0xFF6B6259', '0xFF9AA3AB')
_js = _js.replace('v.setFloat(R.id.wm, "setAlpha", dk0(p) ? 0.10f : 0.05f);', 'v.setFloat(R.id.wm, "setAlpha", 0f);')
open(_kj, 'w').write(_js)

# ---- Stash language across the inner screens ----
_CSS2 = """
.screen:not(.home){background:transparent}
.screen{padding-bottom:calc(env(safe-area-inset-bottom) + 118px)}
.sheet{z-index:30;padding-bottom:calc(env(safe-area-inset-bottom) + 22px)}
.scrim{z-index:25}
.opt{background:#F4F6F7;border:1px solid #E6E9EC;border-radius:18px}
.opt .ic{background:#E9ECEE!important;color:#0B0C0D!important}
.opt b{color:#0B0C0D}
.opt span{color:#6B7278}
.ric,.item .dot,.cat .ic,.c-work .ic,.c-home .ic,.c-me .ic,.c-mom .ic,.dot.cd{background:#EFF1F3!important;color:#0B0C0D!important}
.piecard .pieh b{color:#0B0C0D}
.grp{background:#fff;border-radius:20px}
.grph .dot{background:#EFF1F3!important;color:#0B0C0D!important}
.goal .gi{background:#0B0C0D!important;color:#fff!important}
.gpct{color:#0B0C0D!important}
.bar,.gbar{background:#E6E9EC}
.chev{color:#8A929A}
.empty,.empty2{color:#8A929A}
.swc.on{box-shadow:0 0 0 2px #0B0C0D}
"""
open('web/style.css', 'a').write("\n" + _CSS2)
_pal = "const PALETTE = [['#EFF1F3', '#0B0C0D'], ['#E3E7EB', '#3A4148'], ['#D6DEE8', '#4A5A6B'], ['#CFE0FF', '#3C6FB8'], ['#DDEBE6', '#2F6E5C'], ['#EDE7F3', '#5B4B8A'], ['#F2E6D9', '#8A6B3F'], ['#F3DEDE', '#9B4A4A']];"
_aj = open('web/app.js', encoding='utf-8').read()
import re as _re
_aj2 = _re.sub(r"const PALETTE = \[[^\]]*(?:\][^\]]*)*?\];", _pal, _aj, count=1)
if _aj2 != _aj:
    open('web/app.js', 'w', encoding='utf-8').write(_aj2)

# ---- stars back on the balance (masked until double-tapped), like before 2.0.70 ----
_aj = open('web/app.js', encoding='utf-8').read()
_aj = _aj.replace('<div class="amt" data-act="editWallet">${money(S.wallet)}<small>',
                  '<div class="amt" data-act="walletTap">${reveal ? money(S.wallet) : \'*****\'}<small>')
_aj = _aj.replace('<div class="sub">صرفت النهاردة ${money(ttot)} ج.م</div>',
                  '<div class="sub">صرفت النهاردة ${reveal ? money(ttot) : \'***\'} ج.م${reveal ? \'\' : \' · دوس مرتين\'}</div>')
open('web/app.js', 'w', encoding='utf-8').write(_aj)
open('web/style.css', 'a').write("\n.hero .amt[data-act=walletTap]{letter-spacing:2px}\n.hero .amt[data-act=walletTap] small{letter-spacing:0}\n")

# ---- muted tile icon colours (approved mockup tones) ----
_MUTED = "const MUTED = ['#4F7566', '#5C6B80', '#8A6A4B', '#7E6B8A', '#8A7A4B', '#5B6B7E', '#6E7F6A', '#7A5F5F'];\n"
_aj = open('web/app.js', encoding='utf-8').read()
if 'const MUTED' not in _aj:
    _aj = _aj.replace('const cloneCats = () =>', _MUTED + 'const cloneCats = () =>', 1)
_aj = _aj.replace('<span class="ti" style="color:${c.deep}">',
                  '<span class="ti" style="color:${MUTED[S.cats.indexOf(c) % MUTED.length]}">')
_aj = _aj.replace('<i style="width:${Math.max(w, 3)}%;background:${c.deep}"></i>',
                  '<i style="width:${Math.max(w, 3)}%;background:${MUTED[S.cats.indexOf(c) % MUTED.length]}"></i>')
open('web/app.js', 'w', encoding='utf-8').write(_aj)

# ---- new icon (green wallet + gold coin + S stitch) ----
import sys as _sys
_sys.path.insert(0, 'tools')
import mk_icon as _mk
_mk.OUT = '.'
_mk.build_all()


_SPCSS = """#splash{position:fixed;inset:0;z-index:9999;background:#0B0C0D;display:grid;place-items:center;overflow:hidden;animation:spout .45s ease 1.5s forwards}
#splash.spskip{animation:spout .2s ease forwards}
#splash .spvig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 47%,rgba(0,0,0,0) 26%,rgba(0,0,0,.5) 74%,rgba(0,0,0,.88) 100%)}
#splash .spgrn{position:absolute;inset:0;pointer-events:none;opacity:.07;mix-blend-mode:overlay;background:url(grain2.png) 0 0/170px 170px}
#splash .splock{position:relative;display:flex;flex-direction:column;align-items:center;gap:15px}
#splash .spicw{position:relative}
#splash .spic{display:block;width:66px;height:66px;border-radius:17px;animation:spicA .55s cubic-bezier(.2,1.15,.35,1) both}
#splash .spwmw{position:relative;width:200px;color:#F0E2C2}
#splash .spwm{display:block;width:100%;height:auto}
#splash .spwm g g{transform-box:fill-box;transform-origin:50% 60%;animation:spLA .5s cubic-bezier(.22,.9,.3,1) both}
#splash .spwm g g:nth-child(1){animation-delay:.16s}#splash .spwm g g:nth-child(2){animation-delay:.22s}#splash .spwm g g:nth-child(3){animation-delay:.28s}#splash .spwm g g:nth-child(4){animation-delay:.34s}#splash .spwm g g:nth-child(5){animation-delay:.40s}
#splash .spsweep{position:absolute;inset:0;opacity:0;background-image:linear-gradient(100deg,rgba(255,255,255,0) 38%,rgba(255,250,232,.95) 50%,rgba(255,255,255,0) 62%);background-size:260% 100%;background-repeat:no-repeat;-webkit-mask-image:url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAzNDAyIDcxNCI+PGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCw3MTQpIHNjYWxlKDEsLTEpIj48cGF0aCBkPSJNMjU5IC0xMFExOTUgLTEwIDE1My4wIDkuNVExMTEgMjkgOTAuMCA2MC41UTY5IDkyIDY5IDEyNlE2OSAxNDggNzcuNSAxNjAuNVE4NiAxNzMgMTA1IDE3M1ExMDUgODQgMTQzLjUgNDIuMFExODIgMCAyNjAgMFEzMzUgMCAzNzIuMCA0My4wUTQwOSA4NiA0MDkgMTY0UTQwOSAyMDUgMzkyLjUgMjM1LjBRMzc2IDI2NSAzNDAuNSAyOTEuNVEzMDUgMzE4IDI0OCAzNDlRMTk3IDM3NyAxNjIuMCA0MDQuMFExMjcgNDMxIDEwOS4wIDQ2Ni41UTkxIDUwMiA5MSA1NTZROTEgNjA0IDExMy41IDY0Mi4wUTEzNiA2ODAgMTc2LjUgNzAyLjBRMjE3IDcyNCAyNzIgNzI0UTMyMCA3MjQgMzU3LjUgNzA5LjBRMzk1IDY5NCA0MTYuMCA2NjkuMFE0MzcgNjQ0IDQzNyA2MTNRNDM3IDU2OSAzOTkgNTY5UTM5OSA2NDYgMzY3LjAgNjgwLjBRMzM1IDcxNCAyNzEgNzE0UTIwMiA3MTQgMTY2LjUgNjcyLjVRMTMxIDYzMSAxMzEgNTU5UTEzMSA1MTYgMTQ3LjAgNDg2LjVRMTYzIDQ1NyAxOTMuNSA0MzQuNVEyMjQgNDEyIDI2OSAzODdRMzE1IDM2MSAzNTYuNSAzMzQuMFEzOTggMzA3IDQyMy41IDI2OS41UTQ0OSAyMzIgNDQ5IDE3M1E0NDkgOTMgNDAwLjUgNDEuNVEzNTIgLTEwIDI1OSAtMTBaICIvPjxwYXRoIGQ9Ik03NDggMFYxMEg4MDJRODQxIDEwIDg1Mi41IDI1LjVRODY0IDQxIDg2NCA5NVY3MDBINzIxUTY3NCA3MDAgNjU5LjUgNjgzLjBRNjQ1IDY2NiA2NDMgNjE4TDY0MCA1NThINjMwTDYzNiA3MTRIMTEzOEwxMTQ0IDU1OEgxMTM0TDExMzEgNjE4UTExMjkgNjY2IDExMTQuNSA2ODMuMFExMTAwIDcwMCAxMDUzIDcwMEg5MDdWOTVROTA3IDQxIDkxOS4wIDI1LjVROTMxIDEwIDk2OSAxMEgxMDIyVjBaICIvPjxwYXRoIGQ9Ik0xMjcyIDBWMTBIMTI5M1ExMzE2IDEwIDEzMjguMCAxNC4wUTEzNDAgMTggMTM0Ny4wIDI5LjVRMTM1NCA0MSAxMzYyIDY0TDE1ODYgNzE0SDE2MDZMMTgzOCA1OVExODQ1IDM3IDE4NTEuNSAyNy4wUTE4NTggMTcgMTg2OS4wIDEzLjVRMTg4MCAxMCAxOTAyIDEwSDE5MTlWMEgxNjk5VjEwSDE3MzRRMTc3MSAxMCAxNzgxLjUgMTcuNVExNzkyIDI1IDE3OTIgNDFRMTc5MiA1MSAxNzg3LjUgNjguMFExNzgzIDg1IDE3NzcuMCAxMDIuMFExNzcxIDExOSAxNzY4IDEyOEwxNzIyIDI1OUgxNDQxTDEzOTYgMTMwUTEzOTMgMTIxIDEzODcuNSAxMDQuMFExMzgyIDg3IDEzNzcuMCA3MC4wUTEzNzIgNTMgMTM3MiA0MlExMzcyIDI1IDEzODQuMCAxNy41UTEzOTYgMTAgMTQzNyAxMEgxNDg2VjBaTTE0NDUgMjY5SDE3MTlMMTY0MCA0OTZRMTYyNSA1MzkgMTYwOC41IDU4OS4wUTE1OTIgNjM5IDE1ODEgNjcyUTE1NzUgNjU0IDE1NjUuMCA2MjMuMFExNTU1IDU5MiAxNTQ0LjAgNTYwLjVRMTUzMyA1MjkgMTUyNiA1MDhaICIvPjxwYXRoIGQ9Ik0yMjkyIC0xMFEyMjI4IC0xMCAyMTg2LjAgOS41UTIxNDQgMjkgMjEyMy4wIDYwLjVRMjEwMiA5MiAyMTAyIDEyNlEyMTAyIDE0OCAyMTEwLjUgMTYwLjVRMjExOSAxNzMgMjEzOCAxNzNRMjEzOCA4NCAyMTc2LjUgNDIuMFEyMjE1IDAgMjI5MyAwUTIzNjggMCAyNDA1LjAgNDMuMFEyNDQyIDg2IDI0NDIgMTY0UTI0NDIgMjA1IDI0MjUuNSAyMzUuMFEyNDA5IDI2NSAyMzczLjUgMjkxLjVRMjMzOCAzMTggMjI4MSAzNDlRMjIzMCAzNzcgMjE5NS4wIDQwNC4wUTIxNjAgNDMxIDIxNDIuMCA0NjYuNVEyMTI0IDUwMiAyMTI0IDU1NlEyMTI0IDYwNCAyMTQ2LjUgNjQyLjBRMjE2OSA2ODAgMjIwOS41IDcwMi4wUTIyNTAgNzI0IDIzMDUgNzI0UTIzNTMgNzI0IDIzOTAuNSA3MDkuMFEyNDI4IDY5NCAyNDQ5LjAgNjY5LjBRMjQ3MCA2NDQgMjQ3MCA2MTNRMjQ3MCA1NjkgMjQzMiA1NjlRMjQzMiA2NDYgMjQwMC4wIDY4MC4wUTIzNjggNzE0IDIzMDQgNzE0UTIyMzUgNzE0IDIxOTkuNSA2NzIuNVEyMTY0IDYzMSAyMTY0IDU1OVEyMTY0IDUxNiAyMTgwLjAgNDg2LjVRMjE5NiA0NTcgMjIyNi41IDQzNC41UTIyNTcgNDEyIDIzMDIgMzg3UTIzNDggMzYxIDIzODkuNSAzMzQuMFEyNDMxIDMwNyAyNDU2LjUgMjY5LjVRMjQ4MiAyMzIgMjQ4MiAxNzNRMjQ4MiA5MyAyNDMzLjUgNDEuNVEyMzg1IC0xMCAyMjkyIC0xMFogIi8+PHBhdGggZD0iTTI2ODIgMFYxMEgyNzE4UTI3NTYgMTAgMjc2OC4wIDI1LjVRMjc4MCA0MSAyNzgwIDk1VjYyMFEyNzgwIDY3MyAyNzY4LjAgNjg4LjVRMjc1NiA3MDQgMjcxOCA3MDRIMjY4MlY3MTRIMjkyM1Y3MDRIMjg4NVEyODQ3IDcwNCAyODM1LjAgNjg4LjVRMjgyMyA2NzMgMjgyMyA2MTlWMzc5SDMyMTNWNjE5UTMyMTMgNjczIDMyMDEuMCA2ODguNVEzMTg5IDcwNCAzMTUxIDcwNEgzMTEzVjcxNEgzMzU0VjcwNEgzMzE4UTMyODAgNzA0IDMyNjguMCA2ODguNVEzMjU2IDY3MyAzMjU2IDYyMFY5NVEzMjU2IDQxIDMyNjguMCAyNS41UTMyODAgMTAgMzMxOCAxMEgzMzU0VjBIMzExM1YxMEgzMTUxUTMxODkgMTAgMzIwMS4wIDI1LjVRMzIxMyA0MSAzMjEzIDk1VjM2OUgyODIzVjk1UTI4MjMgNDEgMjgzNS4wIDI1LjVRMjg0NyAxMCAyODg1IDEwSDI5MjNWMFoiLz48L2c+PC9zdmc+);mask-image:url(data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAzNDAyIDcxNCI+PGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMCw3MTQpIHNjYWxlKDEsLTEpIj48cGF0aCBkPSJNMjU5IC0xMFExOTUgLTEwIDE1My4wIDkuNVExMTEgMjkgOTAuMCA2MC41UTY5IDkyIDY5IDEyNlE2OSAxNDggNzcuNSAxNjAuNVE4NiAxNzMgMTA1IDE3M1ExMDUgODQgMTQzLjUgNDIuMFExODIgMCAyNjAgMFEzMzUgMCAzNzIuMCA0My4wUTQwOSA4NiA0MDkgMTY0UTQwOSAyMDUgMzkyLjUgMjM1LjBRMzc2IDI2NSAzNDAuNSAyOTEuNVEzMDUgMzE4IDI0OCAzNDlRMTk3IDM3NyAxNjIuMCA0MDQuMFExMjcgNDMxIDEwOS4wIDQ2Ni41UTkxIDUwMiA5MSA1NTZROTEgNjA0IDExMy41IDY0Mi4wUTEzNiA2ODAgMTc2LjUgNzAyLjBRMjE3IDcyNCAyNzIgNzI0UTMyMCA3MjQgMzU3LjUgNzA5LjBRMzk1IDY5NCA0MTYuMCA2NjkuMFE0MzcgNjQ0IDQzNyA2MTNRNDM3IDU2OSAzOTkgNTY5UTM5OSA2NDYgMzY3LjAgNjgwLjBRMzM1IDcxNCAyNzEgNzE0UTIwMiA3MTQgMTY2LjUgNjcyLjVRMTMxIDYzMSAxMzEgNTU5UTEzMSA1MTYgMTQ3LjAgNDg2LjVRMTYzIDQ1NyAxOTMuNSA0MzQuNVEyMjQgNDEyIDI2OSAzODdRMzE1IDM2MSAzNTYuNSAzMzQuMFEzOTggMzA3IDQyMy41IDI2OS41UTQ0OSAyMzIgNDQ5IDE3M1E0NDkgOTMgNDAwLjUgNDEuNVEzNTIgLTEwIDI1OSAtMTBaICIvPjxwYXRoIGQ9Ik03NDggMFYxMEg4MDJRODQxIDEwIDg1Mi41IDI1LjVRODY0IDQxIDg2NCA5NVY3MDBINzIxUTY3NCA3MDAgNjU5LjUgNjgzLjBRNjQ1IDY2NiA2NDMgNjE4TDY0MCA1NThINjMwTDYzNiA3MTRIMTEzOEwxMTQ0IDU1OEgxMTM0TDExMzEgNjE4UTExMjkgNjY2IDExMTQuNSA2ODMuMFExMTAwIDcwMCAxMDUzIDcwMEg5MDdWOTVROTA3IDQxIDkxOS4wIDI1LjVROTMxIDEwIDk2OSAxMEgxMDIyVjBaICIvPjxwYXRoIGQ9Ik0xMjcyIDBWMTBIMTI5M1ExMzE2IDEwIDEzMjguMCAxNC4wUTEzNDAgMTggMTM0Ny4wIDI5LjVRMTM1NCA0MSAxMzYyIDY0TDE1ODYgNzE0SDE2MDZMMTgzOCA1OVExODQ1IDM3IDE4NTEuNSAyNy4wUTE4NTggMTcgMTg2OS4wIDEzLjVRMTg4MCAxMCAxOTAyIDEwSDE5MTlWMEgxNjk5VjEwSDE3MzRRMTc3MSAxMCAxNzgxLjUgMTcuNVExNzkyIDI1IDE3OTIgNDFRMTc5MiA1MSAxNzg3LjUgNjguMFExNzgzIDg1IDE3NzcuMCAxMDIuMFExNzcxIDExOSAxNzY4IDEyOEwxNzIyIDI1OUgxNDQxTDEzOTYgMTMwUTEzOTMgMTIxIDEzODcuNSAxMDQuMFExMzgyIDg3IDEzNzcuMCA3MC4wUTEzNzIgNTMgMTM3MiA0MlExMzcyIDI1IDEzODQuMCAxNy41UTEzOTYgMTAgMTQzNyAxMEgxNDg2VjBaTTE0NDUgMjY5SDE3MTlMMTY0MCA0OTZRMTYyNSA1MzkgMTYwOC41IDU4OS4wUTE1OTIgNjM5IDE1ODEgNjcyUTE1NzUgNjU0IDE1NjUuMCA2MjMuMFExNTU1IDU5MiAxNTQ0LjAgNTYwLjVRMTUzMyA1MjkgMTUyNiA1MDhaICIvPjxwYXRoIGQ9Ik0yMjkyIC0xMFEyMjI4IC0xMCAyMTg2LjAgOS41UTIxNDQgMjkgMjEyMy4wIDYwLjVRMjEwMiA5MiAyMTAyIDEyNlEyMTAyIDE0OCAyMTEwLjUgMTYwLjVRMjExOSAxNzMgMjEzOCAxNzNRMjEzOCA4NCAyMTc2LjUgNDIuMFEyMjE1IDAgMjI5MyAwUTIzNjggMCAyNDA1LjAgNDMuMFEyNDQyIDg2IDI0NDIgMTY0UTI0NDIgMjA1IDI0MjUuNSAyMzUuMFEyNDA5IDI2NSAyMzczLjUgMjkxLjVRMjMzOCAzMTggMjI4MSAzNDlRMjIzMCAzNzcgMjE5NS4wIDQwNC4wUTIxNjAgNDMxIDIxNDIuMCA0NjYuNVEyMTI0IDUwMiAyMTI0IDU1NlEyMTI0IDYwNCAyMTQ2LjUgNjQyLjBRMjE2OSA2ODAgMjIwOS41IDcwMi4wUTIyNTAgNzI0IDIzMDUgNzI0UTIzNTMgNzI0IDIzOTAuNSA3MDkuMFEyNDI4IDY5NCAyNDQ5LjAgNjY5LjBRMjQ3MCA2NDQgMjQ3MCA2MTNRMjQ3MCA1NjkgMjQzMiA1NjlRMjQzMiA2NDYgMjQwMC4wIDY4MC4wUTIzNjggNzE0IDIzMDQgNzE0UTIyMzUgNzE0IDIxOTkuNSA2NzIuNVEyMTY0IDYzMSAyMTY0IDU1OVEyMTY0IDUxNiAyMTgwLjAgNDg2LjVRMjE5NiA0NTcgMjIyNi41IDQzNC41UTIyNTcgNDEyIDIzMDIgMzg3UTIzNDggMzYxIDIzODkuNSAzMzQuMFEyNDMxIDMwNyAyNDU2LjUgMjY5LjVRMjQ4MiAyMzIgMjQ4MiAxNzNRMjQ4MiA5MyAyNDMzLjUgNDEuNVEyMzg1IC0xMCAyMjkyIC0xMFogIi8+PHBhdGggZD0iTTI2ODIgMFYxMEgyNzE4UTI3NTYgMTAgMjc2OC4wIDI1LjVRMjc4MCA0MSAyNzgwIDk1VjYyMFEyNzgwIDY3MyAyNzY4LjAgNjg4LjVRMjc1NiA3MDQgMjcxOCA3MDRIMjY4MlY3MTRIMjkyM1Y3MDRIMjg4NVEyODQ3IDcwNCAyODM1LjAgNjg4LjVRMjgyMyA2NzMgMjgyMyA2MTlWMzc5SDMyMTNWNjE5UTMyMTMgNjczIDMyMDEuMCA2ODguNVEzMTg5IDcwNCAzMTUxIDcwNEgzMTEzVjcxNEgzMzU0VjcwNEgzMzE4UTMyODAgNzA0IDMyNjguMCA2ODguNVEzMjU2IDY3MyAzMjU2IDYyMFY5NVEzMjU2IDQxIDMyNjguMCAyNS41UTMyODAgMTAgMzMxOCAxMEgzMzU0VjBIMzExM1YxMEgzMTUxUTMxODkgMTAgMzIwMS4wIDI1LjVRMzIxMyA0MSAzMjEzIDk1VjM2OUgyODIzVjk1UTI4MjMgNDEgMjgzNS4wIDI1LjVRMjg0NyAxMCAyODg1IDEwSDI5MjNWMFoiLz48L2c+PC9zdmc+);-webkit-mask-size:100% 100%;mask-size:100% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;animation:spsweepA .72s cubic-bezier(.4,.1,.3,1) .90s both}
#splash .spline{width:0;height:1px;background:linear-gradient(90deg,transparent,#E9C86A,transparent);animation:splnA .62s cubic-bezier(.2,.8,.2,1) .92s forwards}
@keyframes spicA{from{opacity:0;transform:translateY(16px) scale(.88);filter:drop-shadow(0 0 0 rgba(240,226,194,0))}to{opacity:1;transform:none;filter:drop-shadow(0 0 16px rgba(240,226,194,.28))}}
@keyframes spLA{from{opacity:0;transform:translateY(26px);filter:blur(3px)}to{opacity:1;transform:none;filter:blur(0)}}
@keyframes spsweepA{0%{opacity:0;background-position:230% 0}14%{opacity:1}60%{opacity:1}100%{opacity:0;background-position:-130% 0}}
@keyframes splnA{to{width:200px}}
@keyframes spout{to{opacity:0;visibility:hidden}}
.wm-mini{width:96px;margin:0 auto 14px;color:var(--ink);opacity:.92}
.wm-mini svg{display:block;width:100%;height:auto}
@media (prefers-reduced-motion: reduce){#splash{display:none}}
"""
# ---- branded launch animation: variant A "sweep" (owner picked A) ----
_WM = '<svg class="spwm" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3402 714" role="img" aria-label="STASH"><g transform="translate(0,714) scale(1,-1)"><g><path fill="currentColor" d="M259 -10Q195 -10 153.0 9.5Q111 29 90.0 60.5Q69 92 69 126Q69 148 77.5 160.5Q86 173 105 173Q105 84 143.5 42.0Q182 0 260 0Q335 0 372.0 43.0Q409 86 409 164Q409 205 392.5 235.0Q376 265 340.5 291.5Q305 318 248 349Q197 377 162.0 404.0Q127 431 109.0 466.5Q91 502 91 556Q91 604 113.5 642.0Q136 680 176.5 702.0Q217 724 272 724Q320 724 357.5 709.0Q395 694 416.0 669.0Q437 644 437 613Q437 569 399 569Q399 646 367.0 680.0Q335 714 271 714Q202 714 166.5 672.5Q131 631 131 559Q131 516 147.0 486.5Q163 457 193.5 434.5Q224 412 269 387Q315 361 356.5 334.0Q398 307 423.5 269.5Q449 232 449 173Q449 93 400.5 41.5Q352 -10 259 -10Z "/></g><g><path fill="currentColor" d="M748 0V10H802Q841 10 852.5 25.5Q864 41 864 95V700H721Q674 700 659.5 683.0Q645 666 643 618L640 558H630L636 714H1138L1144 558H1134L1131 618Q1129 666 1114.5 683.0Q1100 700 1053 700H907V95Q907 41 919.0 25.5Q931 10 969 10H1022V0Z "/></g><g><path fill="currentColor" d="M1272 0V10H1293Q1316 10 1328.0 14.0Q1340 18 1347.0 29.5Q1354 41 1362 64L1586 714H1606L1838 59Q1845 37 1851.5 27.0Q1858 17 1869.0 13.5Q1880 10 1902 10H1919V0H1699V10H1734Q1771 10 1781.5 17.5Q1792 25 1792 41Q1792 51 1787.5 68.0Q1783 85 1777.0 102.0Q1771 119 1768 128L1722 259H1441L1396 130Q1393 121 1387.5 104.0Q1382 87 1377.0 70.0Q1372 53 1372 42Q1372 25 1384.0 17.5Q1396 10 1437 10H1486V0ZM1445 269H1719L1640 496Q1625 539 1608.5 589.0Q1592 639 1581 672Q1575 654 1565.0 623.0Q1555 592 1544.0 560.5Q1533 529 1526 508Z "/></g><g><path fill="currentColor" d="M2292 -10Q2228 -10 2186.0 9.5Q2144 29 2123.0 60.5Q2102 92 2102 126Q2102 148 2110.5 160.5Q2119 173 2138 173Q2138 84 2176.5 42.0Q2215 0 2293 0Q2368 0 2405.0 43.0Q2442 86 2442 164Q2442 205 2425.5 235.0Q2409 265 2373.5 291.5Q2338 318 2281 349Q2230 377 2195.0 404.0Q2160 431 2142.0 466.5Q2124 502 2124 556Q2124 604 2146.5 642.0Q2169 680 2209.5 702.0Q2250 724 2305 724Q2353 724 2390.5 709.0Q2428 694 2449.0 669.0Q2470 644 2470 613Q2470 569 2432 569Q2432 646 2400.0 680.0Q2368 714 2304 714Q2235 714 2199.5 672.5Q2164 631 2164 559Q2164 516 2180.0 486.5Q2196 457 2226.5 434.5Q2257 412 2302 387Q2348 361 2389.5 334.0Q2431 307 2456.5 269.5Q2482 232 2482 173Q2482 93 2433.5 41.5Q2385 -10 2292 -10Z "/></g><g><path fill="currentColor" d="M2682 0V10H2718Q2756 10 2768.0 25.5Q2780 41 2780 95V620Q2780 673 2768.0 688.5Q2756 704 2718 704H2682V714H2923V704H2885Q2847 704 2835.0 688.5Q2823 673 2823 619V379H3213V619Q3213 673 3201.0 688.5Q3189 704 3151 704H3113V714H3354V704H3318Q3280 704 3268.0 688.5Q3256 673 3256 620V95Q3256 41 3268.0 25.5Q3280 10 3318 10H3354V0H3113V10H3151Q3189 10 3201.0 25.5Q3213 41 3213 95V369H2823V95Q2823 41 2835.0 25.5Q2847 10 2885 10H2923V0Z"/></g></g></svg>'
_SPLASH = ('<div id="splash" aria-hidden="true"><div class="spvig"></div><div class="spgrn"></div>'
 '<div class="splock"><div class="spicw"><img class="spic" src="icon-192.png" alt=""></div>'
 '<div class="spwmw">' + _WM + '<div class="spsweep"></div></div><i class="spline"></i></div></div>'
 '<script>(function(){var s=document.getElementById("splash");if(!s)return;var gone=false;'
 'function kill(){if(gone)return;gone=true;s.classList.add("spskip");setTimeout(function(){if(s.parentNode)s.parentNode.removeChild(s)},260)}'
 's.addEventListener("pointerdown",kill,{passive:true});setTimeout(kill,1950);'
 'if(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches){if(s.parentNode)s.parentNode.removeChild(s)}})();</script>\n')
_idx = open('web/index.html', encoding='utf-8').read()
if 'id="splash"' in _idx:
    _idx = re.sub(r'<div id="splash".*?</script>', lambda m: _SPLASH, _idx, count=1, flags=re.S)
else:
    _idx = _idx.replace('<script src="sync.js"></script>', _SPLASH + '<script src="sync.js"></script>', 1)
open('web/index.html', 'w', encoding='utf-8').write(_idx)

_sc = open('web/style.css', encoding='utf-8').read()
_sc = re.sub(r'\n#splash\{position:fixed.*?@media \(prefers-reduced-motion: reduce\)\{#splash\{display:none\}\}\n', '\n', _sc, count=1, flags=re.S)
_sc = re.sub(r'\n\.wm-mini\{[^}]*\}\n\.wm-mini svg\{[^}]*\}\n', '\n', _sc)
open('web/style.css', 'w', encoding='utf-8').write(_sc + '\n' + _SPCSS)

_aj = open('web/app.js', encoding='utf-8').read()
_wm_mini = '<div class="wm-mini">' + _WM + '</div>'
if 'wm-mini' in _aj:
    _aj = re.sub(r'<div class="wm-mini">.*?</svg></div>', lambda m: _wm_mini, _aj, count=1, flags=re.S)
else:
    _h = 'body = `<div class="sheet">${sheetHead(\'\u0627\u0644\u062d\u0633\u0627\u0628\u0627\u062a\')}'
    if _h in _aj:
        _aj = _aj.replace(_h, _h + _wm_mini, 1)
open('web/app.js', 'w', encoding='utf-8').write(_aj)




exec(open('tools/mk_theme.py', encoding='utf-8').read())
import re,shutil
A='android/assets/'
for f in ['index.html','dark.html','style.css','dark.css','app.js','sync.js','icon.svg','moto.png','avatar.jpg','grain2.png','favicon.png','icon-192.png','icon-512.png']:
    shutil.copy('web/'+f,A+f)
for f in ['index.html','dark.html']:
    s=open(A+f).read()
    s=re.sub(r'<link rel="preconnect"[^>]*>\n?','',s)
    s=re.sub(r'<link href="https://fonts[^>]*>','<link rel="stylesheet" href="fonts.css">',s)
    open(A+f,'w').write(s)
a=open(A+'app.js').read()
a=a.replace("const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} try { if (window.__sync) window.__sync.changed(); } catch (e) {} };","const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} try { if (window.__sync) window.__sync.changed(); } catch (e) {} try { if (window.Android) window.Android.sync(String(S.wallet), String(todayTotal())); } catch (e) {} };")
inj="""window.__drain = () => { try { const q = JSON.parse(window.Android.drain() || '[]'); if (!q.length) return; q.forEach(e => { S.expenses.unshift({ id: uid(), cat: e.cat, kind: e.kind, title: e.title, items: [], total: e.total, ts: e.ts }); S.wallet = Math.round((S.wallet - e.total) * 100) / 100; }); save(); render(); } catch (err) {} };
window.__afterPull = () => { try { if (window.Android) window.Android.sync(String(S.wallet), String(todayTotal())); } catch (e) {} };
window.__update = o => { upd = { name: o.versionName, notes: o.notes, busy: false }; render(); };
window.__updState = () => { if (upd) { upd.busy = false; render(); } };
if (window.Android) { window.__drain(); try { window.Android.theme(window.__theme || 'light'); } catch (e) {} try { const u = window.Android.updateInfo(); if (u) window.__update(JSON.parse(u)); } catch (e) {} }
"""
assert "\nrender();\nwindow.__day();\n})();" in a
a=a.replace("\nrender();\nwindow.__day();\n})();","\n"+inj+"render();\nwindow.__day();\ntry { if (window.Android) window.Android.sync(String(S.wallet), String(todayTotal())); } catch (e) {}\n})();")
open(A+'app.js','w').write(a)

# الويدجت بياخد الأقسام من نفس الـ state: أي حفظ أو تشغيل بيبعت اللستة الحالية
_push = "window.Android.sync(String(S.wallet), String(todayTotal()))"
_wrap = "(window.Android.sync(String(S.wallet), String(todayTotal())),window.Android.cats&&window.Android.cats(JSON.stringify(S.cats.map(function(c){return{id:c.id,name:c.name,bg:c.bg,deep:c.deep}}))))"
a = a.replace(_push, _wrap)
assert "window.Android.cats" in a
open(A+'app.js','w').write(a)
