"""Praxis product page: the whole journey, shown working, in the design of the Hyper Pragma page.

Umar, 30 Dec 2026: "Set up your forward deployed engineering capability": deep domain expertise, a great AI
system architect and a great sales engineer working together on one complex problem, then the complete workflow
(company, launch, founder CRM, system design, simulation, technical proposal), scroll by scroll like Hyper Pragma.

The demonstration is the founder run of 27 Dec 2026. Tidewell Pump Watch (the company) and Tern Harbor (the
city) are made up, and the page says so; the design, its questions, its numbers and the proposal are what
Praxis really produced for them. Rules: no real customer or person, no prices, never how a move or a lesson is
chosen, never a competitor, never "world's first". What a visitor needs to get in lives on /praxis/access/
(product_pages.py). Styles, motion and components come from pragma_page.py, so both pages move alike.

    python tools/product_pages.py      (calls build() for /praxis/)
"""
from __future__ import annotations

import json
import re

import brand
import pragma_page as pp

BASE, E = pp.BASE, pp.E
ACCESS_URL = f"{BASE}/praxis/access/"
MOVED = ("watch", "engineers", "enterprise", "padi-line")  # sections of the old page that now live on /praxis/access/

CSS = """
.pw .app.solo{grid-template-columns:1fr;padding:0}.pw .app.solo .mn{padding:22px 24px}
.pw .sd .co{font:600 12.5px var(--pf-d);padding:6px 8px 8px}
.pw.dk{--p-bg:#0e1116;--p-sf:#161b22;--p-sk:#1d232c;--p-ac2:rgba(255,255,255,.08);--p-ln:rgba(255,255,255,.1);--p-ln2:rgba(255,255,255,.2);--p-ink:#eef1f6;--p-ink2:#aeb7c4;--p-mu:#7f8a99;--p-ac:#a98bff;--p-acs:rgba(140,105,255,.16);--p-ok:#3ecf95;--p-oks:rgba(62,207,149,.14);border-color:rgba(33,27,44,.5)}
.pw.dk .bar i{background:#2b323d}.pw.dk .bt.pr{background:#5200ff;border-color:#5200ff}
.pw .rise{opacity:0;transform:translateY(6px);transition:opacity .5s,transform .6s cubic-bezier(.16,1,.3,1);transition-delay:var(--d,0ms)}.pw.live .rise{opacity:1;transform:none}
.pw .lbx{font:500 9.5px var(--pf-m);letter-spacing:.08em;text-transform:uppercase;color:var(--p-mu);margin:0 0 6px}
.pw .two{display:grid;grid-template-columns:1fr 1fr;gap:16px}.pw .two.wide{grid-template-columns:1.35fr 1fr}.pw .two.hd{grid-template-columns:1fr auto;align-items:end;margin-bottom:10px}.pw .wk{display:flex;align-items:center;gap:7px;font:500 10px var(--pf-m);letter-spacing:.08em;color:var(--p-ac);text-transform:uppercase}.pw .wk::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--p-ac);animation:phb 1.3s ease-in-out infinite}
.pw .big{font:300 27px/1.12 var(--sans);letter-spacing:-.025em;margin:8px 0 14px;color:var(--p-ink)}
.pw .ev{border:1px solid var(--p-ln);border-left:2px solid var(--p-ac);border-radius:0 8px 8px 0;background:var(--p-sf);padding:9px 12px;margin-bottom:7px;font-size:12px}.pw .ev small{display:block;color:var(--p-mu);font-size:10.8px;margin-top:2px}
.pw .rowl{display:flex;justify-content:space-between;gap:10px;align-items:center;padding:7.5px 0;border-bottom:1px solid var(--p-ln);font-size:11.8px}.pw .rowl:last-child{border-bottom:0}.pw .rowl small{color:var(--p-mu);font-size:10.5px;white-space:nowrap}
.pw .box{border:1px solid var(--p-ln);border-radius:10px;background:var(--p-sf);padding:12px 14px}
/* setup */
.pw .chap{display:flex;gap:18px;font:500 10.5px var(--pf-t);color:var(--p-mu);margin-bottom:26px}.pw .chap span{flex:0 0 92px;padding-bottom:6px;border-bottom:1.5px solid var(--p-ln2)}.pw .chap .on{color:var(--p-ink);border-color:var(--p-ink)}
.pw .setup{display:grid;grid-template-columns:.8fr 1fr;gap:26px;align-items:start}
.pw .q1 .say{margin:0 0 16px;color:var(--p-ink2);font-size:12px}.pw .q1 .ty{min-height:132px;font:400 14.5px/1.5 var(--pf-t);border-bottom:1px solid var(--p-ln2);padding-bottom:10px}
.pw .brnd{margin-top:16px}.pw .sws{display:flex;gap:7px;align-items:center;margin-top:7px}.pw .sws i{width:22px;height:22px;border-radius:50%}.pw .sws i.on{box-shadow:0 0 0 2px var(--p-bg),0 0 0 3.5px var(--p-ink)}.pw .sws b{font:700 12px var(--pf-t);margin-right:8px}
.pw .site{border-radius:9px;overflow:hidden;background:#fff;color:#14181f;border:1px solid rgba(255,255,255,.2)}
.pw .site .nv{display:flex;align-items:center;gap:9px;padding:9px 12px;font-size:7.5px;color:#4a5361;border-bottom:1px solid #e8eaee}.pw .site .nv *{white-space:nowrap}.pw .site .nv b{font-size:10px;color:#14181f;margin-right:auto}.pw .site .nv em,.pw .site .cta2 em{font-style:normal;background:#0e7c86;color:#fff;border-radius:3px;padding:3px 7px;font-weight:500}
.pw .site .hr{background:linear-gradient(150deg,#10161d,#1c2832);color:#fff;padding:22px 18px 20px}.pw .site .hr small{font:500 7px var(--pf-m);letter-spacing:.1em;color:#9fb0c0}.pw .site .hr h6{font:700 19px/1.14 var(--pf-t);letter-spacing:-.02em;margin:8px 0 8px;max-width:17em}.pw .site .hr p{font-size:9px;line-height:1.5;color:#c4ced9;margin:0 0 12px;max-width:38em}
.pw .site .cta2{display:flex;gap:7px;font-size:8.5px}.pw .site .cta2 span{border:1px solid rgba(255,255,255,.5);border-radius:3px;padding:3px 8px}
.pw .site .p4{padding:14px 18px 16px}.pw .site .p4 b{font:700 13px var(--pf-t)}.pw .site .p4 div{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-top:9px}.pw .site .p4 div span{border-top:1.5px solid #0e7c86;padding-top:5px;font-size:8px;color:#4a5361}
/* launch */
.pw .ln4{max-width:none}.pw .ln{display:grid;grid-template-columns:22px 1fr auto;gap:2px 12px;align-items:center;padding:13px 0;border-bottom:1px solid var(--p-ln);font-size:14px}.pw .ln::before{content:"✓";width:20px;height:20px;border-radius:50%;background:var(--p-oks);color:var(--p-ok);display:grid;place-items:center;font-size:11px;grid-row:1/3}.pw .ln small{grid-column:2;color:var(--p-mu);font-size:11px}.pw .ln .bt{grid-column:3;grid-row:1/3}
.pw .sayit{margin-top:16px;display:flex;align-items:center;gap:12px;border:1px solid rgba(140,105,255,.45);background:var(--p-acs);border-radius:12px;padding:12px 15px;font-size:12px;color:var(--p-ink2)}.pw .sayit q{quotes:"“" "”";font:500 14px var(--pf-d);color:var(--p-ink);white-space:nowrap}
/* founder CRM */
.pw .tabsx{display:flex;gap:4px;flex-wrap:wrap;margin:0 0 12px}.pw .tabsx span{font-size:10.5px;padding:4px 9px;border-radius:6px;color:var(--p-ink2)}.pw .tabsx .on{background:var(--p-sf);color:var(--p-ink);font-weight:500;box-shadow:0 0 0 1px var(--p-ln)}
.pw .opp h5{font:600 13.5px/1.3 var(--pf-t);margin:0 0 5px}.pw .opp .mta span{white-space:nowrap}.pw .opp .mta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:11px;color:var(--p-ink2);margin-bottom:11px}.pw .fld small{display:block;color:var(--p-mu);font-size:10.3px;margin-bottom:1px}.pw .fld{font-size:11.6px;line-height:1.45}
.pw .g2{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px}.pw .fm{margin-top:10px;border-top:1px solid var(--p-ln);padding-top:9px}
.pw .mv{margin-bottom:9px}.pw .mv h5{font:600 13px var(--pf-t);margin:0 0 3px}.pw .mv h5 em{font-style:normal;font-weight:400;color:var(--p-mu)}.pw .mv p{margin:0 0 8px;font-size:11.6px}.pw .mv .fld{margin-bottom:5px}.pw .ans{display:flex;gap:5px;flex-wrap:wrap;margin-top:6px}.pw .ans .bt{height:23px;font-size:10.5px;padding:0 8px;border-radius:6px}.pw .ans .bt.on{background:var(--p-ink);color:#fff;border-color:var(--p-ink)}
.pw .kn p{margin:0;font-size:11.8px}.pw .kn div{padding:6px 0;border-bottom:1px solid var(--p-ln)}.pw .kn div:last-child{border:0}.pw .kn small{color:var(--p-mu);font-size:10.3px}.pw h6.hx{font:600 12.5px var(--pf-t);margin:13px 0 4px}
/* design */
.pw .req{font:400 12px/1.55 var(--pf-t);max-height:132px;overflow:hidden;-webkit-mask-image:linear-gradient(#000 62%,transparent);mask-image:linear-gradient(#000 62%,transparent)}.pw .req p{margin:0 0 8px}
.pw .qu{margin-top:12px}.pw .qu .qq{font-size:12.6px;line-height:1.45;margin:0 0 4px}.pw .qu .wh{font-size:11px;color:var(--p-mu);margin:0 0 9px}.pw .opts{display:flex;flex-wrap:wrap;gap:6px}.pw .opts span{border:1px solid var(--p-ln2);border-radius:6px;padding:6px 10px;font-size:11px}.pw .opts .rc{border-color:var(--p-ac);background:var(--p-acs)}.pw .opts .rc i{font:500 8.5px var(--pf-m);letter-spacing:.06em;color:var(--p-ac);margin-left:7px;font-style:normal}
.pw .arch{position:relative;display:grid;grid-template-columns:1fr .92fr 1.12fr 1fr;gap:30px;align-items:center;margin-top:10px}.pw .arch .cl2{position:relative;z-index:1;display:flex;flex-direction:column;gap:5px}.pw .arch .nd2{border:1px solid var(--p-ln);background:var(--p-sf);border-radius:7px;padding:6.5px 9px;font-size:10.8px;line-height:1.3}.pw .arch .nd2 small{display:block;color:var(--p-mu);font-size:9.6px}.pw .arch .onto{border:1px solid rgba(140,105,255,.5);background:var(--p-acs);border-radius:10px;padding:9px;gap:4px}.pw .arch .onto .nd2{padding:3.8px 8px;font:500 10px var(--pf-m)}
.pw .arch svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.pw .arch path{fill:none;stroke:var(--p-ac);stroke-width:1.2;opacity:.6;stroke-dasharray:3 6;animation:flw 1.4s linear infinite}@keyframes flw{to{stroke-dashoffset:-18}}
.pw .simv{position:relative;aspect-ratio:16/9;background:#10161d}.pw .simv video{display:block;width:100%;height:100%;object-fit:cover}.pw .simv i.h{position:absolute}.pw.sim .app.solo{min-height:0!important;display:block}.pw.sim .app.solo .mn{padding:0}
/* proposal */
.pw .pro{display:grid;grid-template-columns:.95fr 1fr;gap:22px}.pw .pgs{position:relative;height:432px}.pw .pgs img{position:absolute;display:block;width:74%;height:auto;border:1px solid var(--p-ln2);box-shadow:0 10px 26px rgba(33,20,66,.18);background:#fff}.pw .pgs img:nth-child(1){right:0;top:58px}.pw .pgs img:nth-child(2){right:13%;top:30px}.pw .pgs img:nth-child(3){left:0;top:0}
.pw .inc{display:grid;grid-template-columns:repeat(59,1fr);gap:3px 0;margin-top:8px}.pw .inc i{height:9px;border-radius:2px;background:linear-gradient(90deg,#7d5cff,#5200ff)}.pw .kp{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.pw .kp b{display:block;font:600 20px var(--pf-d)}.pw .kp span{font-size:10.3px;color:var(--p-mu)}
.pg .fside .step{font:500 11px var(--mono);letter-spacing:.08em;text-transform:uppercase;color:#5200ff;margin:0 0 12px}.pg .ents a{color:var(--ink)}
.pg .close .cta{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}.pg .close .sm{margin:22px auto 0;font:400 15px/1.55 var(--sans);color:var(--muted-l);max-width:52ch}
.pg .depth .doc details.ev52{border:1px solid var(--rule-l);padding:0 18px;margin:16px 0}.pg .depth .doc details.ev52 summary{cursor:pointer;padding:16px 0;font:500 16px var(--sans);color:var(--ink)}.pg .depth .doc>.box+h2{margin-top:48px}.pg .depth .doc .tw{overflow-x:auto}.pg .depth .doc .grid{display:grid;grid-template-columns:1fr 1fr;gap:14px 28px}.pg .depth .doc .card{border-top:1px solid var(--rule-l);padding-top:12px;font:400 16px/1.6 var(--sans);color:rgba(30,31,43,.86)}.pg .depth .doc .card h3{margin:0 0 6px}@media (max-width:640px){.pg .depth .doc .grid{grid-template-columns:1fr}}
@media (max-width:820px){.pw .app.solo .mn{padding:16px 14px}.pw .setup,.pw .two,.pw .two.wide,.pw .two.hd,.pw .g2,.pw .pro{grid-template-columns:1fr}.pw .arch{grid-template-columns:1fr;gap:10px}.pw .arch svg{display:none}.pw .sayit{flex-direction:column;align-items:flex-start}.pw .ln{font-size:13px}.pw .chap span{flex:1}.pw .site .nv span{display:none}.pw .pgs{height:380px}}
@media (prefers-reduced-motion:reduce){.pw .rise{opacity:1;transform:none;transition:none}.pw .arch path,.pw .wk::before{animation:none}}
"""

# What this page adds to pragma_page.JS: an answer that types itself, and the recorded simulation, which plays only on screen.
JS = r"""<script>(function(){var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
var MOVED=%s;if(MOVED.indexOf(location.hash.slice(1))>=0)location.replace('%s'+location.hash);
/* the pinned sections grow the page after it opens, so a link to a part of it lands again once they have */
else if(location.hash.length>1){var moved=0;['wheel','touchstart','keydown'].forEach(function(k){addEventListener(k,function(){moved=1},{passive:true,once:true})});
 [300,1100,2200].forEach(function(ms){setTimeout(function(){var e=document.getElementById(location.hash.slice(1));if(e&&!moved)e.scrollIntoView({behavior:'instant'})},ms)})}
document.querySelectorAll('[data-ty]').forEach(function(p){var t=p.getAttribute('data-ty'),iv=null;if(still||!('IntersectionObserver' in window))return;
 new IntersectionObserver(function(es){es.forEach(function(e){clearInterval(iv);if(!e.isIntersecting)return;var i=0;p.textContent='';iv=setInterval(function(){i+=2;p.textContent=t.slice(0,i);if(i>=t.length)clearInterval(iv)},34)})},{threshold:.4}).observe(p)});
document.querySelectorAll('.simv video').forEach(function(v){if(still){v.controls=true;return}
 new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){v.preload='auto';var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.2}).observe(v)});
/* the design's wires, drawn between the boxes wherever the columns land */
function wires(){document.querySelectorAll('.arch').forEach(function(a){var s=a.querySelector('[data-wires]'),z=a.getBoundingClientRect().width/a.offsetWidth||1,o=a.getBoundingClientRect(),c=[].slice.call(a.querySelectorAll('.cl2')),d='';
 function pt(e,right){var r=e.getBoundingClientRect();return[((right?r.right:r.left)-o.left)/z,(r.top+r.height/2-o.top)/z]}
 function link(f,t){var p=pt(f,1),q=pt(t,0),m=(p[0]+q[0])/2;d+='<path d="M'+p[0]+' '+p[1]+' C'+m+' '+p[1]+' '+m+' '+q[1]+' '+q[0]+' '+q[1]+'"/>'}
 function kids(e){return [].slice.call(e.querySelectorAll('.nd2'))}
 var ob=kids(c[1]),md=kids(c[2]),pp=kids(c[3]);kids(c[0]).forEach(function(e,i){link(e,ob[1+i*2.5|0])});md.forEach(function(e,i){link(ob[1+i*2],e);link(e,pp[i*pp.length/md.length|0])});s.innerHTML=d})}
wires();addEventListener('resize',wires);addEventListener('load',wires);if(document.fonts)document.fonts.ready.then(wires);
/* the simulation jumps to the moment a callout is about */
document.querySelectorAll('.simv video').forEach(function(v){var g=v.closest('.fgroup'),at=[0,8.8,9.2],n=null;if(still||!g)return;
 setInterval(function(){var full=Date.now()<(g._hold||0),k=full?null:g._n;if(k===n||(k!=null&&v.readyState<1))return;n=k;if(k!=null&&(k===0||v.currentTime<8.6||v.currentTime>11.5))v.currentTime=at[k]},200)});
})();</script>""" % (json.dumps(MOVED), ACCESS_URL)

rise = lambda i: f'style="--d:{i * 130}ms"'
SAYS = "We listen to the pumps in small water utilities and tell the crew which one will fail next, days before it does. I ran maintenance for a coastal water district for eleven years."


def win(inner: str, label: str, side: str = "", cls: str = "") -> str:
    return (f'<div class="pw{" " + cls if cls else ""}"><div class="bar"><i></i><i></i><i></i><span>{E(label)}</span></div>'
            f'<div class="app{"" if side else " solo"}">{side}<div class="mn">{inner}</div></div></div>')


def crm(inner: str, active: str) -> str:
    items = ("Giga Sales", "Follow-ups", "Relationships", "Net new moves", "Sales kit", "What it knows", "Dashboard", "Companies", "Contacts", "Deals", "Activities")
    side = '<aside class="sd"><div class="co">Tidewell Pump Watch</div>' + "".join(f'<a class="{"on" if i == active else ""}">{E(i)}</a>' for i in items) + "</aside>"
    return win(inner, "TIDEWELL PUMP WATCH · CRM", side)


def ev(i, t, d, k=""):
    return f'<div class="ev rise {k}" {rise(i)}>{E(t)}<small>{E(d)}</small></div>'


def expert_view() -> str:
    lenses = [("First principles", "the physics of the problem"), ("Case studies", "what was built, and what failed"), ("Tooling and recency", "what is current today"), ("Hardware", "what survives on site"),
              ("Rules and regulations", "what the law asks for"), ("Approach", "how to phase it"), ("History", "how the field got here"), ("Domain fusion", "what neighbouring fields know")]
    return win('<div class="wk">Working now</div><div class="big">AI domain expert</div><div class="two"><div>'
               + ev(1, "Read the requirement", "627 words, in the city's own language", "e1") + ev(2, "Recognised the sector", "Energy and utilities: sewer lift stations", "e1")
               + ev(3, "Went through what Praxis knows about it", "All eight lenses gave sourced knowledge", "e2") + ev(4, "Checked today's sources", "On the web, before anything was drafted", "e3")
               + ev(5, "Handed the architect one page", "What matters most for this city, and why", "e3")
               + '</div><div class="box lens"><p class="lbx">Eight lenses on one problem</p>' + "".join(f'<div class="rowl"><span>{E(a)}</span><small>{E(b)}</small></div>' for a, b in lenses)
               + "</div></div>", "PRAXIS · TERN HARBOR OVERFLOW WATCH", cls="dk")


MODELS = [("Hours until a well overflows", "Chronos-2"), ("Which pump is weakening", "TSPulse R1"), ("Rain, weak pump, blockage or broken pipe", "Mitra v2"),
          ("Warnings at the station when links are down", "Granite TTM r3"), ("The operator's work surface", "gpt-oss-120b"), ("The reason, in plain words", "gpt-oss-20b")]


def architect_view() -> str:
    return win('<div class="wk">Working now</div><div class="big">AI system architect</div><div class="two"><div>'
               + ev(1, "Drafted the whole system", "13 object types, 21 scope items, 3 phases", "e1") + ev(2, "Looked for ways it could fail", "16 hazards named, 16 covered", "e2")
               + ev(3, "Checked it against the physics", "How fast a well fills, how fast a pump can empty it", "e2") + ev(4, "Sized the hardware", "One 80 GB class GPU, in the city's own server room", "e3")
               + ev(5, "Plan ready", "Every main choice comes with its reason", "e1")
               + '</div><div class="box mdl"><p class="lbx">A model for each job, open weight</p>' + "".join(f'<div class="rowl"><span>{E(a)}</span><small>{E(b)}</small></div>' for a, b in MODELS)
               + '<div class="rowl"><small>All Apache-2.0. All on the customer\'s own hardware.</small></div></div></div>', "PRAXIS · TERN HARBOR OVERFLOW WATCH", cls="dk")


FIRST = ("Hello, I read about the overflow in this month's storm and I am sorry your crews had that night. I ran maintenance for a coastal water district for eleven years. "
         "We can't stop the rain. What we do is listen to the pumps and tell the crew which one will fail next, days before it does. Would twenty minutes be useful?")
KIT = [("Company presentation", "PDF"), ("Sales brief", "PDF"), ("Company profile", "Word"), ("Capability statement", "Word"), ("Sales deck", "PowerPoint")]


def sales_view() -> str:
    return crm('<h4>Tern Harbor Public Works</h4><p class="sub">Everything you need before the first meeting.</p><div class="two wide"><div>'
               f'<div class="box msg rise" {rise(1)}><p class="lbx">First message</p><div class="fld">{E(FIRST)}</div></div>'
               f'<div class="box prp rise" style="margin-top:10px;--d:420ms"><p class="lbx">From the design</p><div class="rowl"><span>Technical proposal</span><small>14 pages</small></div><div class="rowl"><span>Functional specification</span><small>42 pages</small></div></div>'
               f'</div><div class="box kit rise" {rise(2)}><p class="lbx">Sales kit, in your brand</p>' + "".join(f'<div class="rowl"><span>{E(a)}</span><small>{E(b)}</small></div>' for a, b in KIT)
               + '<div class="rowl"><span>Four platform decks</span><small>PowerPoint</small></div></div></div>', "Sales kit")


def chapters(n: int) -> str:
    return '<div class="chap">' + "".join(f'<span class="{"on" if i <= n else ""}">{t}</span>' for i, t in enumerate(("Company", "Launch", "Customers"))) + "</div>"


def setup_view() -> str:
    return win(chapters(0) + f'<div class="setup"><div><div class="q1"><div class="big" style="margin-top:0">Nora, what are you building?</div><p class="say">Say it like you\'d tell a friend. We\'ll make the rest.</p><div class="ty" data-ty="{E(SAYS)}">{E(SAYS)}</div></div>'
               '<div class="brnd"><p class="lbx">Made from your words</p><div class="sws"><b>Tidewell Pump Watch</b><i class="on" style="background:#0e7c86"></i><i style="background:#2563eb"></i><i style="background:#b45309"></i><i style="background:#4d7c0f"></i></div></div></div>'
               '<div class="site"><div class="nv"><b>Tidewell Pump Watch</b><span>Praxis</span><span>Insights</span><span>About</span><em>Request a deployment</em></div>'
               '<div class="hr"><small>SOVEREIGN AI · ENERGY AND UTILITIES · CORPUS CHRISTI, TEXAS</small><h6>We listen to your pumps and tell you which one will fail next, days before it does</h6><p>Tidewell Pump Watch builds and runs sovereign AI for energy and utilities on four platforms the customer owns.</p><div class="cta2"><em>Request a deployment</em><span>Watch it run</span></div></div>'
               '<div class="p4"><b>Four platforms, one system you own.</b><div><span>Praxis designs it</span><span>Hyper Ontology models it</span><span>Hyper Pragma runs it</span><span>Hyper Engram remembers</span></div></div></div></div>', "PRAXIS · SET UP", cls="dk")


def launch_view() -> str:
    rows = [("Your website is live", "On its own address, with your words and your colours", "Open", "l1"), ("Your sales kit is ready", "Nine documents and decks in your brand", "See it", "l2"),
            ("Your agreements are ready", "Drafts to read before your first deal", "Read", "l2"), ("Your CRM is ready", "It is yours alone", "Open", "l3")]
    return win(chapters(1) + '<div class="big" style="margin-top:0">Launching Tidewell Pump Watch</div><div class="ln4">'
               + "".join(f'<div class="ln rise {k}" {rise(i * 2)}><span>{E(a)}</span><small>{E(b)}</small><span class="bt">{E(c)}</span></div>' for i, (a, b, c, k) in enumerate(rows))
               + '</div><div class="sayit"><q>Set me up.</q><span>Connect your CRM to your own Claude and say this. Four routines start working for you every weekday morning.</span></div>', "PRAXIS · LAUNCH", cls="dk")


def opp_view() -> str:
    f = lambda t, d, k="": f'<div class="fld {k}"><small>{E(t)}</small>{E(d)}</div>'
    tabs = "".join(f'<span class="{"on" if t == "Opportunity Timeline" else ""}">{t}</span>' for t in ("Accounts", "Model", "Evidence", "Opportunity Timeline", "Event Timeline", "Connection Timeline", "Partnership Timeline"))
    return crm(f'<h4>Giga Sales</h4><div class="tabsx" style="margin-top:8px">{tabs}</div><div class="box opp"><div class="top"><h5>Tern Harbor reports a sewage overflow after its pump station could not keep up with the storm</h5>'
               '<div class="mta"><span>Tern Harbor Public Works</span><span>United States</span><span class="pill">Pump failure early warning</span><span class="pill ok">New</span></div></div><div class="g2 why">'
               + f("Why now", "Two days of rain overwhelmed a lift station and sewage reached a stream. The city reported it to the state, so its sewer reliability is under review.")
               + f("What to sell", "Early warning on the lift stations, starting with the six that feed each other in a chain, before the next storm.")
               + f("Who to reach", "The public works director, then the operations manager.")
               + f("It is not real if", "The cause was rain alone, and the city sees no problem with its pumps.", "nr")
               + f'</div><div class="fm">{f("First message", FIRST)}</div></div>'
               '<div class="box opp" style="margin-top:8px;opacity:.75"><h5 style="margin:0">Marrow Inlet opens a study of its oldest pump stations</h5></div>', "Giga Sales")


def moves_view() -> str:
    f = lambda t, d: f'<div class="fld"><small>{E(t)}</small>{E(d)}</div>'
    btn = lambda on="": '<div class="ans">' + "".join(f'<span class="bt{" on" if t == on else ""}">{E(t)}</span>' for t in ("I'm doing it", "Done", "It worked", "It did not work", "Not for me")) + "</div>"
    mv = lambda i, t, em, p, a, b, c, on: (f'<div class="box mv mv{i} rise" {rise(i)}><h5>{E(t)}{" <em>" + E(em) + "</em>" if em else ""}</h5><p>{E(p)}</p><div class="wy">{f("Why now", a)}<div class="g2">{f("First step", b)}{f("What would show it worked", c)}</div></div>{btn(on)}</div>')
    return crm('<h4>Net new moves</h4><p class="sub">Two or three things each morning that are worth your own time and that nobody is doing yet. Nothing is sent or changed by a move.</p>'
               + mv(1, "Call Tern Harbor before the council meets", "", "Ask the public works director for twenty minutes, with the overflow as the reason.",
                    "The overflow is on the council's agenda next week, and nobody from your side has called yet.", "Open Tern Harbor on the Giga Sales page and call the office.", "A call in the diary this week.", "I'm doing it")
               + mv(3, "Offer one pump service firm a shared pilot", "(a try: nothing like it was done before)", "Ask the firm that already services these pumps to run one pilot with you.",
                    "Two firms have waited on your partnership timeline for a week, and neither was asked.", "Write to the first firm only.", "The firm names one customer within two weeks.", ""), "Net new moves")


def knows_view() -> str:
    rt = [("Relationship graph", "Finds who wrote to you and keeps your contacts up to date", "05:00"), ("Daily follow-up", "Finds whom you owe an answer, and drafts it", "05:20"),
          ("LinkedIn follow-up", "Prepares the next message to people who accepted your invitation", "05:40"), ("Giga Sales", "Researches the companies to win, the openings and the people to meet", "06:00")]
    kn = lambda xs: '<div class="kn">' + "".join(f'<div><p>{E(a)}</p><small>{E(b)}</small></div>' for a, b in xs) + "</div>"
    return crm('<h4>What it knows</h4><h6 class="hx" style="margin-top:8px">Your routines</h6><div class="box rt" style="padding:4px 14px">'
               + "".join(f'<div class="rowl"><span><b style="font-weight:600">{E(a)}</b><br><span style="color:var(--p-ink2);font-size:11px">{E(b)}</span></span><small>{c}</small></div>' for a, b, c in rt)
               + '</div><div class="lh"><h6 class="hx">Learned here</h6>'
               + kn([("Public works directors answer when the note names their own station.", "Giga Sales, Tue, Dec 29"), ("Small cities decide after the council meets, so write the week before.", "Giga Sales, Wed, Dec 30")])
               + '</div><div class="so"><h6 class="hx">Still open</h6>' + kn([("Who signs for a ninety day pilot at a city of this size?", "Giga Sales, asked Wed, Dec 30")]) + "</div>", "What it knows")


def intake_view() -> str:
    return win('<div class="two hd"><div><p class="lbx">New design</p><h4>Tern Harbor Overflow Watch</h4></div><span class="bt pr">Design it</span></div>'
               '<div class="box rq"><p class="lbx">Requirement, in the customer\'s words</p><div class="req"><p>We run the sewer system of a small city on the Oregon coast. Twenty eight lift stations push the sewage uphill to one treatment plant. Many feed each other in a chain, so when one falls behind, the next one fills.</p>'
               '<p>Our problem is a night like this. It has rained for two days. At two in the morning one station cannot keep up. The well fills, the sewage comes out of a manhole and runs into a stream, and then into the sea.</p><p>The person on call hears about it from a high level alarm, when it is already too late.</p></div></div>'
               '<div class="box qu"><p class="lbx">Question 4 of 7</p><p class="qq">When a storm takes out the power and the network, how much of the picture must keep working where the data is?</p><p class="wh">Why it matters: it decides where the warnings are made, and how much each station must be able to do alone.</p>'
               '<div class="opts"><span class="rc">Stations keep the warnings, the plant server on its generator keeps the models<i>RECOMMENDED</i></span><span>Basic level alarms only, until the links return</span><span>Everything at every station</span><span>Not known yet</span></div></div>', "PRAXIS · REQUIREMENT", cls="dk")


SOURCES = [("Control system (SCADA)", "level, pumps, alarms"), ("Historian", "three years of readings"), ("Rain gauge and forecast", "what fell, what is coming"), ("Pump curves and drawings", "scanned documents"), ("Maintenance system", "work orders")]
OBJECTS = ["Lift Station", "Wet Well", "Pump", "Telemetry Reading", "Rain Forecast", "Rain Observation", "Radio Link", "Overflow Event", "Work Order", "Station Log", "Operator on Call", "Operator Decision", "Overflow Report"]


def arch_view() -> str:
    nd = lambda a, b="": f'<div class="nd2">{E(a)}{"<small>" + E(b) + "</small>" if b else ""}</div>'
    return win('<h4>System design</h4><p class="sub">Tern Harbor Overflow Watch. Everything runs inside the city\'s own perimeter.</p>'
               f'<div class="arch"><svg data-wires aria-hidden="true"></svg>'
               '<div class="cl2 src2"><p class="lbx">What the city has</p>' + "".join(nd(*s) for s in SOURCES) + "</div>"
               '<div class="cl2 onto"><p class="lbx" style="color:var(--p-ac)">One ontology</p>' + "".join(nd(o) for o in OBJECTS) + "</div>"
               '<div class="cl2 mods"><p class="lbx">A model for each job</p>' + "".join(nd(b, a) for a, b in MODELS) + "</div>"
               '<div class="cl2 ppl"><p class="lbx">What people get</p>' + nd("One page warning", "the evidence and two or three choices, hours ahead") + nd("Living picture", "all twenty eight stations and their chain") + nd("Work order", "for the pump that is weakening") + nd("Report to the state", "ready to check and sign the same day") + "</div></div>"
               '<p class="mt" style="margin:14px 0 0">13 object types, 12 link types. The system never starts a pump and never writes to the control system. The operators make every decision.</p>', "PRAXIS · ARCHITECTURE", cls="dk")


def sim_view() -> str:
    return win('<div class="simv"><video muted loop playsinline preload="none" poster="/assets/praxis/simulation.jpg" aria-label="Simulation of the design: a wet well at a made-up city nears overflow, the operator is warned, the crew is sent, the station recovers"><source src="/assets/praxis/simulation.mp4" type="video/mp4"></video>'
               '<i class="h ph1" style="left:1.6%;top:93.6%;width:35%;height:5.4%"></i><i class="h ch1" style="left:79%;top:7%;width:19.6%;height:20.6%"></i><i class="h tx1" style="left:2.6%;top:55.6%;width:50%;height:28%"></i></div>', "PRAXIS · SIMULATION OF THE DESIGN · MADE-UP CITY", cls="dk sim")


PACK = [("Technical proposal", "PDF and Word, 14 pages"), ("Detailed technical proposal", "PDF and Word, 36 pages"), ("Functional specification", "PDF and Word, 42 pages"), ("Presentation", "PowerPoint")]
INC = [("Zone sketch and shared words", 1, 5), ("Ontology on three years of data", 6, 13), ("Live path and edge units", 14, 21), ("Warnings in the operators' hands", 22, 29), ("Storm drill and state report", 30, 33), ("Wet season pilot, six stations", 34, 47), ("Twenty two more, and handover", 48, 59)]


def proposal_view() -> str:
    img = lambda n, a: f'<img src="/assets/praxis/proposal-{n}.webp" alt="{E(a)}" width="745" height="1053" loading="lazy">'
    return win('<div class="pro"><div class="pgs">' + img("architecture", "Architecture page of the proposal") + img("summary", "Executive summary page of the proposal") + img("cover", "Cover of the technical proposal by Tidewell Pump Watch for Tern Harbor Public Works")
               + '</div><div><h4>Tern Harbor Overflow Watch</h4><p class="sub">Prepared for Tern Harbor Public Works, by Tidewell Pump Watch</p><div class="box pk" style="padding:4px 14px">'
               + "".join(f'<div class="rowl"><span>{E(a)}</span><small>{E(b)}</small></div>' for a, b in PACK)
               + '</div><div class="box pl" style="margin-top:10px"><div class="kp"><div><b>21</b><span>scope items</span></div><div><b>7</b><span>gated increments</span></div><div><b>59</b><span>weeks in all</span></div></div><div class="inc">'
               + "".join(f'<i style="grid-column:{a}/{b + 1};grid-row:{i + 1}" title="{E(t)}"></i>' for i, (t, a, b) in enumerate(INC)) + "</div></div></div></div>", "TIDEWELL PUMP WATCH · PROPOSAL")


TABS = [("AI domain expert", expert_view, [("It reads the requirement in the customer's own words, and works out what kind of problem it really is.", ".e1"), ("It goes through what Praxis knows about that problem, from first principles and past cases to hardware and the law.", ".lens"),
                                           ("It checks today's sources, then hands the architect one page: what matters most here, and why.", ".e3")]),
        ("AI system architect", architect_view, [("It drafts the whole system, not a slide: what to sense, what to model, what to build first.", ".e1"), ("It tries to break its own design. Every hazard it can name has to be covered before the plan is ready.", ".e2"),
                                                 ("It picks an open weight model for each job and sizes the hardware, so the customer can own all of it.", ".mdl")]),
        ("Sales engineer", sales_view, [("It knows whom to call and why now, and writes the first message. You decide when it goes.", ".msg"), ("It keeps your sales kit ready: presentation, capability statement and decks, in your own brand.", ".kit"),
                                        ("It turns the design into the documents you take to the meeting.", ".prp")])]

FEATS = [("Company", "Set up your company", [("It starts with one question. Say what you are building, the way you'd tell a friend.", ".q1"), ("Praxis makes the company from your words: the name, the colours, the message.", ".brnd"),
                                              ("Your website is written while you watch. Click any words on it to change them.", ".site")], setup_view),
         ("Launch", "Launch it", [("Your website goes live on its own address.", ".l1"), ("Your sales kit and your agreements are ready before your first call.", ".l2"),
                                  ("Your own CRM opens. Connect it to your own Claude, say “Set me up”, and it starts working for you.", ".l3,.sayit")], launch_view),
         ("Founder CRM", "Find the problem worth solving", [("The Opportunity Timeline shows what just happened at a company you could help.", ".opp .top"), ("Each opening says why now, what to sell and whom to reach. It also says when it is not real, so you can walk away.", ".why"),
                                                            ("The first message is written. Nothing goes out until you say so.", ".fm")], opp_view),
         ("Founder CRM", "Wake up to net new moves", [("Two or three moves each morning that are worth your own time, and that nobody is doing yet.", ".mv1 h5,.mv1 > p"), ("Each one says why now, the first step, and what would show that it worked.", ".mv1 .wy"),
                                                      ("Tell it what became of the move. Tomorrow's moves are built on your answer.", ".mv1 .ans")], moves_view),
         ("Founder CRM", "A CRM that remembers", [("Four routines run every weekday morning, in your own Claude.", ".rt"), ("What they learn about your customers stays in your company's own memory.", ".lh"),
                                                  ("What they can't answer yet stays open, until a later run finds the answer.", ".so")], knows_view),
         ("System design", "Give Praxis the hard problem", [("Paste what the customer sent you, in their own words.", ".rq"), ("Praxis asks only what decides the design, and tells you why each question matters.", ".qq,.wh"),
                                                            ("Every question comes with a recommended answer. “Not known yet” is an answer too.", ".opts")], intake_view),
         ("System design", "See the whole system", [("It starts from what the customer already has, and only reads from it.", ".src2"), ("One ontology joins it all: stations, wells, pumps, rain, work orders and decisions.", ".onto"),
                                                    ("Each job gets its own open weight model, on the customer's own hardware.", ".mods"), ("People get a warning they can act on, and they make every decision.", ".ppl")], arch_view),
         ("Simulation", "Rehearse the worst night", [("Before anything is built, the design runs: a normal night, the event, the response, the record.", ".ph1"), ("The hours left before an overflow fall from six to about two, while there is still time to act.", ".ch1"),
                                                     ("The system names the station, says what is wrong and proposes the response.", ".tx1")], sim_view),
         ("Technical proposal", "Walk in with the proposal", [("The technical proposal is written from the design, in your own company's name.", ".pgs"), ("The specification, the detailed proposal and the presentation come with it.", ".pk"),
                                                              ("The delivery plan is there too: seven steps, and each one ends with the customer's own decision.", ".pl")], proposal_view)]

ENT = [("For founders", 'Start a forward deployed engineering company for the physical world, on your own. See <a href="https://codeatoms.ai/infinity-founders/">Infinity Founders</a>.'),
       ("For engineers", f'Put a hard requirement in and get a system design out. A free account is enough to begin: <a href="{ACCESS_URL}">see how access works</a>.'),
       ("For enterprises", f'Design your own sovereign systems with your own team, on your own servers. <a href="{brand.COMMERCIAL}">Talk to us</a>.')]
SOURCE = "Tidewell Pump Watch and Tern Harbor are made up for this demonstration. The design, its numbers and its proposal are what Praxis produced for them on 27 December 2026."


def swap(s: str, old: str, new: str) -> str:
    """Replace a piece of the Pragma page that must be there: if that page changes its words, this build stops instead of showing them here."""
    if old not in s:
        raise SystemExit(f"praxis_page: not found in pragma_page: {old[:60]}")
    return s.replace(old, new)


def hero() -> str:
    kb = pp.keyboard()
    st = lambda c, d, t, s="": f'<div class="st {c}" data-d="{d}"{f" data-set={chr(34)}{s}{chr(34)}" if s else ""}>{t}</div>'
    tc = lambda t, q, s="", d=520: st("tc", d, f'{E(t)} <em>· {E(q)}</em><span class="ok">✓</span>', s)
    ask = "We listen to the pumps in small water utilities and tell the crew which one will fail next."
    steps = [st("us", 300, E(ask)), st("mem", 700, "Your company is made: Tidewell Pump Watch"), tc("website", "live", "web=Live"), tc("sales kit", "9 documents, in your brand", "kit=9"), tc("your CRM", "open, and yours alone"),
             st("sd", 800, "An opening: Tern Harbor's pump station overflowed in the storm. Here is why now, and whom to call."), tc("requirement", "627 words, read"), tc("questions", "7 answered", "qs=7"),
             tc("system design", "13 object types, 6 open weight models", "sc=21", 700), tc("pre mortem", "16 hazards named, 16 covered"), tc("simulation", "the worst night, rehearsed"),
             st("wo", 600, "<div><b>Technical proposal</b>In your company's name<br><span>14 pages</span></div><div><b>Functional specification</b>Ready for the engineers<br><span>42 pages</span></div>", "pg=14"), st("sd fin", 700, "Ready for the customer meeting.")]
    rr = lambda t, k, z: f'<div class="rr">{t}<b data-k="{k}" data-0="{z}">{z}</b></div>'
    side = lambda h, xs, on="": f"<h6>{h}</h6>" + "".join(f'<div class="{"tk run" if x == on else "ol"}">{E(x)}</div>' for x in xs)
    ui = ('<div class="ui" aria-hidden="true"><div class="mb"><span class="ap"></span><b>Praxis</b><span>File</span><span>Edit</span><span>View</span><span>Window</span><span>Help</span><span class="rt"><span>◐</span><span>Sun 11:17 AM</span></span><i class="notch"></i></div>'
          '<div class="app"><div class="sb"><div class="tl"><i></i><i></i><i></i></div><a class="nw"><i></i>New design</a>'
          + side("COMPANY", ("Website", "Sales kit", "Agreements")) + side("CUSTOMERS", ("Opportunity Timeline", "Net new moves", "Follow-ups", "Relationships", "What it knows"))
          + side("DESIGNS", ("Tern Harbor Overflow Watch",), "Tern Harbor Overflow Watch") + '<div class="ft"><span><b>N</b>Nora</span></div></div>'
          f'<div class="mn"><div class="hm"><svg class="mk" viewBox="0 0 38 30"><path d="{pp.MARK}"/></svg><h2 data-t="What are you building?">What are you building?</h2><div class="ul"></div>'
          f'<div class="cp"><div class="q ph" data-t="{E(ask)}">Say it like you\'d tell a friend</div><div class="rw"><span class="hi">Enter to start</span><span class="go">↑</span></div></div></div>'
          '<div class="cv"><div class="hd"><b>Tidewell Pump Watch</b><span class="tg">Company · Launch · Customers · Design</span><span class="sm">Working for you</span></div>'
          f'<div class="bd"><div class="cl">{"".join(steps)}</div><div class="rp"><h5>FROM ONE SENTENCE</h5>{rr("Website", "web", "·")}{rr("Sales documents", "kit", "0")}{rr("Questions answered", "qs", "0")}{rr("Scope items", "sc", "0")}{rr("Proposal pages", "pg", "0")}'
          '<div class="jd"><small>TERN HARBOR OVERFLOW WATCH</small><b>Ready</b>for the customer meeting<p>Designed, rehearsed and written up in your company\'s name.</p></div></div></div></div></div></div></div>')
    return ('<section class="phero pre"><div class="bg"></div><div class="stage" aria-hidden="true"><div class="lap"><div class="glow"></div><div class="shd"></div>'
            f'<div class="base"><div class="hinge"></div><div class="spk l"></div><div class="kb">{kb}</div><div class="spk r"></div><div class="tp"></div><div class="lip"></div><div class="front"></div></div>'
            f'<div class="lid"><div class="back"></div><div class="glass"></div><div class="scr">{ui}</div><div class="lbl">CodeNinja Praxis</div></div></div></div><div class="vig"></div><div class="shade"></div>'
            f'<div class="hcopy"><div class="wmb"><h1 class="wmark" aria-label="CodeNinja Praxis"><svg viewBox="0 0 38 30" aria-hidden="true"><path d="{pp.MARK}"/></svg><span>Praxis</span></h1><p class="wtag">Set up your forward deployed engineering capability.</p></div>'
            '<div class="hs"><p>CodeNinja Praxis<br><span class="dim">From one sentence to a technical proposal</span></p><p>Deep domain expertise, an AI system architect and a sales engineer, working together</p>'
            f'<p class="lk"><a href="{ACCESS_URL}">{brand.FREE} →</a></p><p class="lk"><a href="{brand.COMMERCIAL}">{brand.TALK} →</a></p></div></div><div class="scroll" aria-hidden="true"></div></section>')


def check_callouts() -> None:
    """Every callout points at a part of its own screen; a renamed class would leave the focus frame on nothing."""
    for name, view, ps in [(t, v, p) for t, v, p in TABS] + [(h, v, p) for _, h, p, v in FEATS]:
        classes = {c for m in re.findall(r'class="([^"]*)"', view()) for c in m.split()}
        if re.search(r'class="two\b[^"]*" style="[^"]*grid-template-columns', view()):
            raise SystemExit(f"praxis_page: {name!r} sets its columns inline, so they would not stack on a phone; use a class")
        for _, sel in ps:
            missing = [c for c in re.findall(r"\.([\w-]+)", sel) if c not in classes]
            if missing:
                raise SystemExit(f"praxis_page: the callout {sel!r} of {name!r} points at nothing: {missing}")


def body(depth_html: str) -> str:
    check_callouts()
    abc = lambda ps, cls: f'<ol class="{cls}">' + "".join(f'<li data-hl="{E(sel)}"><b>{"ABCD"[j]}</b><p>{E(t)}</p></li>' for j, (t, sel) in enumerate(ps)) + "</ol>"
    tabs = "".join(f'<div class="tp fgroup{" on" if i == 0 else ""}"><div>{v()}</div>{abc(ps, "abc")}</div>' for i, (_, v, ps) in enumerate(TABS))
    btns = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}">{E(t[0])}</button>' for i, t in enumerate(TABS))
    beyond = ('<section class="blk" id="beyond" data-rv><div class="wrap2"><div class="bh"><div><p class="eyebrow">The team</p><h2 data-type>Three experts, one complex problem.</h2></div>'
              "<p>Forward deployed engineering takes deep domain expertise, a great AI system architect and a great sales engineer. In Praxis all three work together, for you.</p></div></div>"
              f'<div class="pin"><div class="stick"><div class="wrap2"><div class="tabs2" role="tablist">{btns}</div><div class="tps">{tabs}</div><p class="src">{E(SOURCE)}</p></div></div></div></section>')
    n = len(FEATS)
    num = lambda i: '<div class="num">' + "<i></i>".join(f"<b>[0.{j + 1}]</b>" if j == i else f"<span>0.{j + 1}</span>" for j in range(max(0, min(i - 1, n - 4)), max(0, min(i - 1, n - 4)) + 4)) + "</div>"
    numbered = "".join(f'<section class="blk fsec" data-rv><div class="fpin"><div class="fstick"><div class="fgrid fgroup" data-hold="1700"><div class="fside">{num(i)}<p class="step">{E(k)}</p><h3 data-type>{E(h)}</h3>{abc(ps, "abc fp")}</div><div class="fstage">{v()}</div></div></div></div></section>'
                       for i, (k, h, ps, v) in enumerate(FEATS))
    tiles = "".join(f'<div class="wc"><span class="op">{E(t)}</span><span class="chip"></span></div>' for t in pp.WALL)
    wall = ('<section class="pwall strip"><video class="wv" autoplay muted loop playsinline preload="metadata" poster="/assets/video/pragma-wall.jpg"><source src="/assets/video/pragma-wall.mp4" type="video/mp4"></video>'
            f'<div class="wg" aria-hidden="true">{tiles}</div><div class="wsh"></div><div class="wcopy"><h2>Built for the physical world.</h2><div class="wside"><p>Mines, ports, plants, grids, pipelines and rail yards. The problem changes. The way you take it on does not.</p></div></div></section>')
    ents = "".join(f"<div><h4>{E(a)}</h4><p>{b}</p></div>" for a, b in ENT)
    dep = swap(swap(pp.depth_layout(depth_html), "How Hyper Pragma works", "How Praxis works"), f'href="{brand.COMMERCIAL}">{brand.TALK}', f'href="{ACCESS_URL}">{brand.FREE}')
    return (f'<main class="pg">{hero()}<section class="pstate" data-rv><div class="ps-top"><span>CodeNinja <i>{{</i> Praxis <i>}}</i></span><a href="{brand.COMMERCIAL}">{brand.TALK}</a></div>'
            '<h2 class="ps-h"><span data-type>One person can do this now.</span><span class="m" data-type>With a whole engineering team behind them.</span></h2>'
            '<div class="ps-foot"><p>Set up the company, find the customer, design the system and write the proposal. Praxis works beside you the whole way.</p><a href="#beyond">Scroll to explore ↓</a></div></section>'
            f'{beyond}{wall}{numbered}'
            f'<section class="blk" data-rv><div class="wrap2"><div class="bh"><div><p class="eyebrow">Who it is for</p><h2 data-type>For people who take on hard problems.</h2></div><p>Start a company with it, design with it, or run it inside your own organisation.</p></div><div class="ents">{ents}</div></div></section>'
            f'<section class="close" id="access" data-rv><div class="wrap2"><h2 data-type>Set up your forward deployed engineering capability.</h2><div class="cta"><a class="btn dk" href="{ACCESS_URL}">{brand.FREE}</a><a class="btn ln" href="{brand.COMMERCIAL}">{brand.TALK}</a></div><p class="sm">Every account is approved by CodeNinja.</p></div></section>'
            f'{dep}</main>')


def build(depth_html: str, ld: list) -> str:
    title = "CodeNinja Praxis: Set Up Your Forward Deployed Engineering Capability | CodeNinja Atoms"
    desc = "Praxis brings deep domain expertise, an AI system architect and a sales engineer together: set up the company, design the system, write the proposal."
    js = swap(pp.JS, "[['on','Run started'],['on g','Graded by the judge'],['on l','Lesson kept'],['on','Next run, with its lessons']]", "[['on','Requirement read'],['on','System designed'],['on l','Worst night rehearsed'],['on g','Proposal ready']]")
    return pp.shell(title, desc, "praxis", ld, CSS, body(depth_html), js + JS)
