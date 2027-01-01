"""Praxis product page: the whole journey, shown working, in the design of the Hyper Pragma page.

Umar, 30 Dec 2026: "Set up your forward deployed engineering capability": deep domain expertise, a great AI
system architect and a great sales engineer working together on one complex problem, then the complete workflow
(company, launch, founder CRM, system design, simulation, technical proposal), scroll by scroll like Hyper Pragma.

The demonstration is the founder run of 27 Dec 2026. Tidewell Pump Watch (the company) and Tern Harbor (the
city) are made up, and the page says so; the design, its questions, its numbers and the proposal are what
Praxis really produced for them. Umar turned down a version with drawn screens the same day: everything shown must be the
product itself, in use, never a redrawing. Rules: no real customer or person, no prices, never how a move or a lesson is
chosen, never a competitor, never "world's first". What a visitor needs to get in lives on /praxis/access/
(product_pages.py). Styles, motion and components come from pragma_page.py, so both pages move alike.

The journey has two parts (Umar, 1 Jan 2027, on Umar Khan's advice after walking it as a founder): the founder's part
(FOUNDER: company, launch, founder CRM) is shown on /infinity-founders/, built here by founder_part() and placed by
infinity_page.py; /praxis/ starts at the hard problem (FILMS). Each page links to the other, and old links land.

    python tools/product_pages.py      (calls build() for /praxis/)
"""
from __future__ import annotations

import json
import pathlib

import brand
import pragma_page as pp

BASE, E = pp.BASE, pp.E
ACCESS_URL = f"{BASE}/praxis/access/"
FOUNDERS_URL = f"{BASE}/infinity-founders/"
FOUNDER_IDS = ("company", "launch", "crm", "opening", "moves", "memory")  # chapters that now live on /infinity-founders/
MOVED = ("watch", "engineers", "enterprise", "padi-line")  # sections of the old page that now live on /praxis/access/

CSS = """
.pg .fsec.pinned .fpin{height:calc(100vh + var(--steps,3) * 46vh)}
.pg .fsec .fgrid{max-width:1560px;grid-template-columns:minmax(270px,.36fr) minmax(0,1fr);align-items:center;gap:clamp(28px,3vw,52px)}
.pg .fsec .fside h3{font-size:clamp(32px,2.9vw,48px);margin-bottom:20px}.pg .fsec .num{margin-bottom:20px}
.pg .fsec .fside .abc li{position:relative;padding:13px 0}.pg .fsec .fside .abc li p{font-size:16px;line-height:1.45}
.pg .fsec .fside .abc li::after{content:"";position:absolute;left:0;bottom:-1px;height:2px;width:calc(var(--p,0) * 100%);background:#5200ff}
.pg .film{border-radius:14px;overflow:hidden;max-width:calc((100vh - var(--hdr,84px) - 120px) * 1.6);margin:0 auto}
.pg .film .scrn{position:relative;aspect-ratio:16/10;background:#0b0d11;overflow:hidden;border-radius:0 0 12px 12px}
.pg .film .cam{position:absolute;inset:0}.pg .film video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.pg .film .fx{position:absolute;display:none}.pg .film .fx.sh{display:block}
.pg .note{font:400 11px/1.5 var(--mono);color:var(--muted-l);margin:12px 0 0;text-align:center}
.pg .trio{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ink)}
.pg .trio a{display:block;padding:26px 30px 30px 0;color:inherit;text-decoration:none;border-bottom:1px solid var(--rule-l)}.pg .trio a+a{padding-left:30px;border-left:1px solid var(--rule-l)}
.pg .trio h4{font:300 clamp(24px,2.1vw,32px)/1.1 var(--sans);letter-spacing:-.02em;margin:0 0 12px;color:var(--ink)}.pg .trio p{font:300 17px/1.5 var(--sans);color:var(--muted-l);margin:0 0 18px}
.pg .trio span{font:500 11px var(--mono);letter-spacing:.06em;text-transform:uppercase;color:#5200ff}
.pg #team .src{margin:26px 0 0}
.phero .scr .reel{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0}
@media (max-width:1100px){.pg .fsec .fgrid{grid-template-columns:minmax(0,1fr)}.pg .film{max-width:none}}
@media (max-width:900px){.pg .trio{grid-template-columns:1fr}.pg .trio a+a{padding-left:0;border-left:0}}
.pg .fsec:not(.pinned) .fgrid{display:flex;flex-direction:column;align-items:stretch;max-width:900px}.pg .fsec:not(.pinned) .fside{display:contents}
.pg .fsec:not(.pinned) .fhead{order:1}.pg .fsec:not(.pinned) .fstage{order:2}.pg .fsec:not(.pinned) .abc{order:3}.pg .fsec:not(.pinned) .fside h3{margin-bottom:0}
.pg .fsec .abc li{cursor:pointer}.pg .fsec .fside .abc li.dim,.pg [data-rv].fsec.rv2 .fp li.dim{opacity:.5}
@media (max-width:700px){.pg .fsec{padding:80px 0}.pg .film .scrn{aspect-ratio:1/1}.pg #moves .scrn,.pg #memory .scrn{background:#fff}.pg .film .cam{inset:auto 0;top:0;aspect-ratio:16/10;transform-origin:0 0;transition:transform .9s cubic-bezier(.65,0,.35,1)}.pg .film .hl{display:none}}
@media (prefers-reduced-motion:reduce){.pg .film .cam{transition:none}}
"""

def swap(s: str, old: str, new: str) -> str:
    """Replace a piece of the Pragma page that must be there: if that page changes its words, this build stops instead of showing them here."""
    if old not in s:
        raise SystemExit(f"praxis_page: not found in pragma_page: {old[:60]}")
    return s.replace(old, new)


# The Pragma page's script, which also hands its pick() to the chapters' script below.
PICK_JS = swap(pp.JS, "var groups=[].slice.call(document.querySelectorAll('.fgroup'));", "window.__pick=pick;var groups=[].slice.call(document.querySelectorAll('.fgroup'));")

# What this page adds to pragma_page.JS: every step plays its own part of the chapter's recording, once, when the reader
# arrives at it; the focus frame waits until the recording shows what the step is about. Where the page does not pin
# (phones, short windows) the recording plays through by itself and the steps light up along with it.
JS = r"""<script>(function(){var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
var MOVED=%s,at=location.hash.slice(1);if(MOVED[at])location.replace(MOVED[at]+location.hash);
var ph=document.querySelector('.phero'),lap=ph.querySelector('.lap'),rl=ph.querySelector('.reel');requestAnimationFrame(function(){requestAnimationFrame(function(){ph.classList.remove('pre')})});
if(!still){var go=rl.play();if(go&&go.catch)go.catch(function(){});new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var q=rl.play();if(q&&q.catch)q.catch(function(){})}else rl.pause()})}).observe(rl);
 addEventListener('scroll',function(){var p=Math.min(1,Math.max(0,scrollY/innerHeight));lap.style.transform='rotateX('+(-26+9*p)+'deg) rotateY('+(-21+9*p)+'deg) translateY('+(p*-4)+'%%)'},{passive:true})}
})();</script>""" % json.dumps({**{k: ACCESS_URL for k in MOVED}, **{c: FOUNDERS_URL for c in FOUNDER_IDS}})

# A link to a chapter, from the other page or an old one, has to land on it.
LAND_JS = r"""<script>(function(){
/* the pinned sections grow the page after it opens, so a link to a part of it lands again once they have */
if(location.hash.length>1){var moved=0;['wheel','touchstart','keydown'].forEach(function(k){addEventListener(k,function(){moved=1},{passive:true,once:true})});
 [300,1100,2200].forEach(function(ms){setTimeout(function(){var e=document.getElementById(location.hash.slice(1));if(e&&!moved)e.scrollIntoView({behavior:'instant'})},ms)})}
})();</script>"""

# The chapters' own script, also used on /infinity-founders/, whose film bands are .film too: only the recordings in .pg are ours.
FILM_JS = r"""<script>(function(){var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.pg .film').forEach(function(w){var g=w.closest('.fgroup'),sec=w.closest('.fsec'),v=w.querySelector('video'),cam=w.querySelector('.cam'),box=w.querySelector('.scrn'),li=[].slice.call(g.querySelectorAll('.abc li')),fx=[].slice.call(w.querySelectorAll('.fx')),
 S=li.map(function(l){return l.dataset.s.split(' ').map(Number)}),cur=-1,vis=0,over=0,wait=0,small=matchMedia('(max-width:700px)');
 function load(){if(v._l)return;v._l=1;v.preload='auto';v.src=v.dataset.src;v.load()}
 /* a host that cannot send part of a file cannot jump inside it: then the whole clip is fetched first */
 v.addEventListener('loadedmetadata',function(){if(v._b||(v.seekable.length&&v.seekable.end(0)>v.duration-1))return;v._b=1;fetch(v.dataset.src).then(function(r){return r.blob()}).then(function(b){v.src=URL.createObjectURL(b);cur=-1})});
 new IntersectionObserver(function(es){if(es[es.length-1].isIntersecting)load()},{rootMargin:'120% 0px'}).observe(w);
 new IntersectionObserver(function(es){vis=es[es.length-1].isIntersecting;if(!vis)v.pause()},{threshold:.35}).observe(w);
 function play(){if(v.paused){var p=v.play();if(p&&p.catch)p.catch(function(){})}}
 function look(n,t){var s=S[n],sh=still||over||t>=s[2];fx.forEach(function(f,j){f.classList.toggle('sh',j===n&&!!sh)});
  li.forEach(function(l,j){l.style.setProperty('--p',j<n?1:j>n?0:over||still?1:Math.max(0,Math.min(1,(t-s[0])/(s[1]-s[0]))).toFixed(3))});
  if(!small.matches){cam.style.transform='';return}
  /* on a phone the camera moves in on what the step is about */
  var W=box.clientWidth,H=box.clientHeight,h=W/1.6,f=s.slice(3),k=1.45,cx=.5,cy=.5;if(f.length){k=Math.max(1.05,Math.min(2.3,96/f[2]));cx=(f[0]+f[2]/2)/100;cy=(f[1]+f[3]/2)/100}
  var x=W/2-cx*W*k,y=H/2-cy*h*k;x=Math.min(0,Math.max(W-W*k,x));y=h*k<=H?(H-h*k)/2:Math.min(0,Math.max(H-h*k,y));cam.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px) scale('+k.toFixed(3)+')'}
 /* a step can also be pressed: the recording goes there */
 li.forEach(function(l,j){l.addEventListener('click',function(){load();wait=0;over=0;if(sec.classList.contains('pinned')){var f=sec.querySelector('.fpin'),R=f.offsetHeight-sec.querySelector('.fstick').offsetHeight;scrollTo({top:f.getBoundingClientRect().top+scrollY-parseInt(getComputedStyle(document.documentElement).getPropertyValue('--hdr')||84)+R*(j+1.4)/(li.length+1),behavior:'smooth'})}
  else{window.__pick(g,j);if(!still&&v.readyState){v.currentTime=S[j][0];cur=j;play()}}})});
 setInterval(function(){var pin=sec.classList.contains('pinned');g._manual=true;if(!v._l||v.readyState<1)return;var n,t=v.currentTime;
  if(still){n=Math.min(S.length-1,g._n||0);if(cur!==n){cur=n;v.currentTime=Math.max(S[n][2],S[n][0]+.05)}look(n,1e9);return}
  if(!vis)return;
  if(!pin){if(wait){if(Date.now()>wait){wait=0;over=0;v.currentTime=0;play()}return}
   if(cur<0){v.currentTime=0;t=0;cur=0}over=0;for(n=0;n<S.length-1&&t>=S[n+1][0];n++);if(n!==cur||g._n!==n){cur=n;window.__pick(g,n)}
   if(v.ended||t>=S[S.length-1][1]-.06){v.pause();over=1;wait=Date.now()+4000}else play();look(n,t);return}
  wait=0;n=Math.min(S.length-1,g._n||0);
  if(n!==cur){over=0;var a=S[n][0];if(!(cur>=0&&n===cur+1&&Math.abs(t-a)<.3))v.currentTime=a;cur=n;t=a}
  if(!v.seeking){if(v.ended||t>=S[n][1]-.06){if(!over){over=1;v.pause()}}else if(!over)play()}
  look(n,t)},60)});
})();</script>"""

# The chapters. Each has one recording, assets/praxis/film/<clip>.mp4 (made with frames of the running product), and its steps:
# (what to look at, from second, to second, second the focus frame lands, (left, top, width, height) of that frame in percent of the picture).
FOUNDER = [
    ("Company", "Say what you are building.", "company", "PRAXIS · YOUR COMPANY", "", [
        ("Tell Praxis what you are building, the way you'd tell a friend.", 0, 8.96, 7.6, (3.5, 38, 38, 50)),
        ("It makes your company from your words. The website writes itself beside you.", 8.96, 16.1, 14.6, (45, 15, 53, 76)),
        ("Say where home is, choose your colour, and press Launch.", 16.1, 23.9, 21.6, (4, 59, 36, 20))]),
    ("Launch", "Your company is live.", "launch", "PRAXIS · LAUNCH", "", [
        ("Your website, sales kit, agreements and CRM are made while you wait.", 0, 4.25, 2.6, (33, 45, 26, 27)),
        ("You are open for business, on your own address.", 4.25, 6.4, 5.4, (26, 19, 48, 48)),
        ("This is the site your customers see.", 6.4, 12, 99, None)]),
    ("Founder CRM", "Your CRM comes with a memory.", "crm", "PRAXIS · YOUR CRM", "The last part is a real Claude conversation, from pictures taken during the run.", [
        ("Your CRM opens. It is yours alone, and it remembers every customer and what worked.", 0, 6.2, 3.4, (29, 34, 42, 38)),
        ("Give that memory to your own Claude, then say “Set me up.”", 6.2, 11.85, 10.2, (25, 24, 51, 42)),
        ("Claude sets up four routines that work for you every weekday morning.", 11.95, 16.6, 13.6, (6, 36, 64, 55))]),
    ("Founder CRM", "It finds a problem worth solving.", "opening", "TIDEWELL PUMP WATCH · CRM", "From public news. The city named here is not a customer and asked for nothing.", [
        ("The Opportunity Timeline shows what just happened, and why now is the time to call.", 0, 5.6, 4.2, (2.5, 25, 54, 22)),
        ("It names the people to reach.", 5.6, 5.7, 0, (2.5, 48, 54, 15)),
        ("It also says when the opening is not real, so you can walk away.", 5.6, 5.7, 0, (56, 48, 43.5, 15)),
        ("The first message is written. You decide if it goes out.", 5.6, 5.7, 0, (2.5, 63.5, 97, 15))]),
    ("Founder CRM", "Wake up to net new moves.", "moves", "TIDEWELL PUMP WATCH · CRM", "The CRM's own words, from public news. The places named are not customers. A name and a phone number are blurred.", [
        ("Each morning your CRM proposes two or three moves worth your own time, that nobody is doing yet.", 0, 4.3, 2.3, (3.5, 18, 92.5, 19)),
        ("Each one says why now, the first step, and what would show it worked.", 4.3, 7.2, 4.6, (3.5, 38.5, 92.5, 33)),
        ("Tell it what became of the move. The next moves are built on your answer.", 7.2, 9.85, 8, (3.5, 78.5, 64, 14))]),
    ("Founder CRM", "It learns your market as it works.", "memory", "TIDEWELL PUMP WATCH · CRM", "A selection of what this CRM wrote down in its first days. The places named are not customers.", [
        ("After its runs it writes down what worked, in plain words, and starts there next time.", 0, 5.2, 2.3, (1.5, 19, 97, 17)),
        ("It finds out which sources settle what the news leaves open.", 5.2, 7.5, 5.3, (1.5, 36, 97, 14)),
        ("What it can't answer yet stays open, until a later run finds the answer.", 7.5, 11.4, 9.1, (1.5, 36.5, 97, 55))]),
]
FILMS = [
    ("System design", "Give Praxis the hard problem.", "intake", "PRAXIS · NEW DESIGN", "", [
        ("Paste what the customer sent you, in their own words.", 0, 11, 8, (4, 22, 66, 26)),
        ("Choose the country and its national stack of open models.", 11, 14.6, 13.2, (4, 58, 66, 16)),
        ("Praxis asks only what the requirement leaves open, and says why it matters.", 14.6, 18.3, 17.4, (7, 23, 85, 47)),
        ("Every question comes with a recommended answer. Send them, and the design begins.", 18.3, 25.2, 24.2, (8, 84, 30, 10))]),
    ("AI domain expert", "The domain expert reads everything.", "expert", "PRAXIS · AT WORK", "Shortened. The real design took 37 minutes.", [
        ("It reads the requirement and works out which industry's rules apply.", 0, 3.72, 2.8, (1, 34, 98, 34)),
        ("Then it reads what Praxis knows about problems like this one, 168 portions of it.", 3.72, 6.7, 5.4, (1, 20, 98, 79)),
        ("It writes its brief and checks today's sources on the web.", 6.7, 11.1, 10.1, (1, 57, 98, 28))]),
    ("AI system architect", "The architect designs the system.", "architect", "PRAXIS · AT WORK", "Shortened. The real design took 37 minutes.", [
        ("It drafts the design, then goes looking for what could go wrong: 16 hazards named, 16 covered.", 0, 4.6, 3.9, (1, 18, 98, 28)),
        ("One ontology holds the whole operation: stations, wells, pumps, alarms and work orders.", 4.67, 8.5, 7, (19, 39, 64, 60)),
        ("It connects to what the customer already runs.", 8.96, 11.2, 10.7, (4, 12, 28.5, 81)),
        ("Everything meets in the ontology, so people and models work from the same picture.", 11.2, 13.1, 11.5, (67, 28, 28, 45))]),
    ("Simulation", "Rehearse the worst night.", "rehearsal", "PRAXIS · SIMULATION", "A simulation of the design. Tern Harbor is made up.", [
        ("The storm hits before anything is built. Watch the hours left before an overflow fall.", 0, 5.4, 2.4, (78.5, 6, 20.5, 19)),
        ("The system names the station and proposes the response. A crew is on the road.", 5.4, 8.8, 6.8, (2, 61, 53, 24)),
        ("The station settles, and every decision is on the record.", 8.8, 10.8, 9.7, (2, 59, 52, 28))]),
    ("Command center", "See what the operators will see.", "command", "TERN HARBOR · COMMAND CENTER", "A simulation of the design, with sample data.", [
        ("One number that matters, live: the hours left before a station overflows.", 0, 4.5, 2.6, (30.5, 17, 68.5, 38)),
        ("The whole operation as one living model, fed by the systems they already have.", 4.6, 9.9, 7.4, (15, 69, 71, 30)),
        ("Agents may only make the moves people have allowed. The rest is held or refused.", 10, 16.3, 13, (31, 37, 67, 41))]),
    ("AI sales engineer", "Walk in with the proposal.", "proposal", "PRAXIS · DELIVERABLES", "The real document Praxis wrote for this design.", [
        ("The whole pack is ready: proposal, specification and presentation, in your company's name.", 0, 4.1, 2.4, (1.5, 26, 94, 46)),
        ("The technical proposal says what will be built, in words the customer can check.", 4.17, 7.5, 6.5, (17, 40, 66, 35)),
        ("The architecture is drawn from the design itself.", 7.5, 13.7, 12.6, (17, 38, 66, 55)),
        ("The delivery plan ends every step with the customer's own decision.", 13.7, 16.4, 15, (17, 61, 66, 38))]),
]


def film(clip: str, label: str, note: str, steps: list) -> str:
    fx = "".join(f'<i class="fx f{j}"' + (f' style="left:{r[0]}%;top:{r[1]}%;width:{r[2]}%;height:{r[3]}%"' if r else "") + "></i>" for j, (_, _, _, _, r) in enumerate(steps))
    return (f'<div class="pw film"><div class="bar"><i></i><i></i><i></i><span>{E(label)}</span></div><div class="scrn"><div class="cam">'
            f'<video muted playsinline preload="none" poster="/assets/praxis/film/{clip}.webp" data-src="/assets/praxis/film/{clip}.mp4" aria-label="{E(label.title())}, recorded in use"></video>{fx}</div></div></div>'
            + (f'<p class="note">{E(note)}</p>' if note else ""))


TRIO = [("AI domain expert", "Reads the requirement the way someone from the industry would, and knows the physics, the rules and the past cases.", "expert"),
        ("AI system architect", "Turns it into one system: the ontology, the models, the hardware, and what happens on a bad night.", "architect"),
        ("AI sales engineer", "Finds the customer, writes the first message, and puts the technical proposal in your hands.", "proposal")]

ENT = [("For founders", f'Start a forward deployed engineering company for the physical world, on your own. See <a href="{FOUNDERS_URL}#company">how the company, its launch and its CRM come about</a>.'),
       ("For engineers", f'Put a hard requirement in and get a system design out. A free account is enough to begin: <a href="{ACCESS_URL}">see how access works</a>.'),
       ("For enterprises", f'Design your own sovereign systems with your own team, on your own servers. <a href="{brand.COMMERCIAL}">Talk to us</a>.')]
SOURCE = "Every screen below is the product itself, replayed from one real run of 27 December 2026 and shortened. {} made up for this demonstration."


def hero() -> str:
    kb = pp.keyboard()
    ui = '<video class="reel" muted loop playsinline preload="auto" poster="/assets/praxis/film/reel.webp" src="/assets/praxis/film/reel.mp4"></video>'
    return ('<section class="phero pre"><div class="bg"></div><div class="stage" aria-hidden="true"><div class="lap"><div class="glow"></div><div class="shd"></div>'
            f'<div class="base"><div class="hinge"></div><div class="spk l"></div><div class="kb">{kb}</div><div class="spk r"></div><div class="tp"></div><div class="lip"></div><div class="front"></div></div>'
            f'<div class="lid"><div class="back"></div><div class="glass"></div><div class="scr">{ui}</div><div class="lbl">CodeNinja Praxis</div></div></div></div><div class="vig"></div><div class="shade"></div>'
            f'<div class="hcopy"><div class="wmb"><h1 class="wmark" aria-label="CodeNinja Praxis"><svg viewBox="0 0 38 30" aria-hidden="true"><path d="{pp.MARK}"/></svg><span>Praxis</span></h1><p class="wtag">Set up your forward deployed engineering capability.</p></div>'
            '<div class="hs"><p>CodeNinja Praxis<br><span class="dim">From one sentence to a technical proposal</span></p><p>Deep domain expertise, an AI system architect and a sales engineer, working together</p>'
            f'<p class="lk"><a href="{ACCESS_URL}">{brand.FREE} →</a></p><p class="lk"><a href="{brand.COMMERCIAL}">{brand.TALK} →</a></p></div></div><div class="scroll" aria-hidden="true"></div></section>')


def check_films() -> None:
    """Every step has its recording, its times run forward and its frame stays inside the picture; otherwise a visitor would watch nothing."""
    root = pathlib.Path(__file__).resolve().parent.parent / "assets/praxis/film"
    if tuple(f[2] for f in FOUNDER) != FOUNDER_IDS:
        raise SystemExit("praxis_page: FOUNDER_IDS must name the founder chapters, or old links to them land nowhere")
    for clip in [f[2] for f in FOUNDER + FILMS] + ["reel"]:
        for ext in ("mp4", "webp"):
            if not (root / f"{clip}.{ext}").is_file():
                raise SystemExit(f"praxis_page: the recording assets/praxis/film/{clip}.{ext} is missing")
    for _, head, clip, _, _, steps in FOUNDER + FILMS:
        last = 0
        for text, a, b, at, r in steps:
            if not (a < b and a >= last - .2) or (r and not (r[0] >= 0 and r[1] >= 0 and r[0] + r[2] <= 100 and r[1] + r[3] <= 100)):
                raise SystemExit(f"praxis_page: the step {text!r} of {head!r} has times or a frame that cannot be shown")
            last = a


def chapters(films: list) -> str:
    """The numbered chapters, each with its recording and the steps that play it."""
    n = len(films)
    num = lambda i: '<div class="num">' + "<i></i>".join(f"<b>[{j + 1:02d}]</b>" if j == i else f"<span>{j + 1:02d}</span>" for j in range(max(0, min(i - 1, n - 4)), max(0, min(i - 1, n - 4)) + 4)) + "</div>"
    li = lambda j, t, a, b, at, r: f'<li data-hl=".f{j}" data-s="{" ".join(str(x) for x in (a, b, at, *(r or ())))}"><b>{"ABCD"[j]}</b><p>{E(t)}</p></li>'
    return "".join(f'<section class="blk fsec" id="{c}" data-rv><div class="fpin"><div class="fstick"><div class="fgrid fgroup" data-hold="1700"><div class="fside"><div class="fhead">{num(i)}<p class="step">{E(k)}</p><h3 data-type>{E(h)}</h3></div>'
                       f'<ol class="abc fp">{"".join(li(j, *st) for j, st in enumerate(steps))}</ol></div><div class="fstage">{film(c, label, note, steps)}</div></div></div></div></section>'
                       for i, (k, h, c, label, note, steps) in enumerate(films))


def founder_part() -> tuple[str, str, str]:
    """The founder's part of the journey for /infinity-founders/: its styles, its sections and its scripts."""
    check_films()
    css = swap(pp.PAGE_CSS, "body{background:#f4f4f2}main.pg{background:#f4f4f2;color:var(--ink)}", ".pg{background:#f4f4f2;color:var(--ink)}") + pp.PCSS + CSS
    intro = ('<section class="blk" id="journey" data-rv><div class="wrap2"><div class="bh"><div><p class="eyebrow">See it happen</p><h2 data-type>From one sentence to your first opening.</h2></div>'
             "<p>Follow one founder, Nora. She says what she is building, and Praxis, the CodeNinja Atoms platform, sets up the company, launches it and finds the first problem worth solving.</p></div>"
             f'<p class="src">{E(SOURCE.format("Tidewell Pump Watch is"))}</p></div></section>')
    onward = ('<section class="blk" id="next" data-rv><div class="wrap2"><div class="bh"><div><p class="eyebrow">What comes next</p><h2 data-type>Then give Praxis the hard problem.</h2></div>'
              f'<p>The design, the rehearsal of the worst night and the technical proposal are on the Praxis page. <a href="{BASE}/praxis/#intake">See how the system gets designed →</a></p></div></div></section>')
    return css, f'<div class="pg">{intro}{chapters(FOUNDER)}{onward}</div>', PICK_JS + LAND_JS + FILM_JS


def body(depth_html: str) -> str:
    check_films()
    trio = "".join(f'<a href="#{c}"><h4>{E(t)}</h4><p>{E(d)}</p><span>Watch it work ↓</span></a>' for t, d, c in TRIO)
    beyond = ('<section class="blk" id="team" data-rv><div class="wrap2"><div class="bh"><div><p class="eyebrow">The team</p><h2 data-type>Three experts, one complex problem.</h2></div>'
              "<p>Now follow one hard problem, from the customer's own words to the proposal on their table.</p></div>"
              f'<div class="trio">{trio}</div><p class="src">{E(SOURCE.format("Tidewell Pump Watch and Tern Harbor are"))} '
              f'Starting a company of your own? <a href="{FOUNDERS_URL}#company">See the founder\'s part first →</a></p></div></section>')
    numbered = chapters(FILMS)
    tiles = "".join(f'<div class="wc"><span class="op">{E(t)}</span><span class="chip"></span></div>' for t in pp.WALL)
    wall = ('<section class="pwall strip"><video class="wv" autoplay muted loop playsinline preload="metadata" poster="/assets/video/pragma-wall.jpg"><source src="/assets/video/pragma-wall.mp4" type="video/mp4"></video>'
            f'<div class="wg" aria-hidden="true">{tiles}</div><div class="wsh"></div><div class="wcopy"><h2>Built for the physical world.</h2><div class="wside"><p>Mines, ports, plants, grids, pipelines and rail yards. The problem changes. The way you take it on does not.</p></div></div></section>')
    ents = "".join(f"<div><h4>{E(a)}</h4><p>{b}</p></div>" for a, b in ENT)
    dep = swap(swap(pp.depth_layout(depth_html), "How Hyper Pragma works", "How Praxis works"), f'href="{brand.COMMERCIAL}">{brand.TALK}', f'href="{ACCESS_URL}">{brand.FREE}')
    return (f'<main class="pg">{hero()}<section class="pstate" data-rv><div class="ps-top"><span>CodeNinja <i>{{</i> Praxis <i>}}</i></span><a href="{brand.COMMERCIAL}">{brand.TALK}</a></div>'
            '<h2 class="ps-h"><span data-type>One person can do this now.</span><span class="m" data-type>With a whole engineering team behind them.</span></h2>'
            '<div class="ps-foot"><p>Set up the company, find the customer, design the system and write the proposal. Praxis works beside you the whole way.</p><a href="#team">Scroll to explore ↓</a></div></section>'
            f'{beyond}{wall}{numbered}'
            f'<section class="blk" data-rv><div class="wrap2"><div class="bh"><div><p class="eyebrow">Who it is for</p><h2 data-type>For people who take on hard problems.</h2></div><p>Start a company with it, design with it, or run it inside your own organisation.</p></div><div class="ents">{ents}</div></div></section>'
            f'<section class="close" id="access" data-rv><div class="wrap2"><h2 data-type>Set up your forward deployed engineering capability.</h2><div class="cta"><a class="btn dk" href="{ACCESS_URL}">{brand.FREE}</a><a class="btn ln" href="{brand.COMMERCIAL}">{brand.TALK}</a></div><p class="sm">Every account is approved by CodeNinja.</p></div></section>'
            f'{dep}</main>')


def build(depth_html: str, ld: list) -> str:
    title = "CodeNinja Praxis: Set Up Your Forward Deployed Engineering Capability | CodeNinja Atoms"
    desc = "Praxis brings deep domain expertise, an AI system architect and a sales engineer together: set up the company, design the system, write the proposal."
    js = swap(PICK_JS, "[['on','Run started'],['on g','Graded by the judge'],['on l','Lesson kept'],['on','Next run, with its lessons']]", "[['on','Requirement read'],['on','System designed'],['on l','Worst night rehearsed'],['on g','Proposal ready']]")
    js = swap(js, "if(ph){var scr=ph.querySelector('.scr'),ui=ph.querySelector('.ui')", "if(ph&&ph.querySelector('.ui')){var scr=ph.querySelector('.scr'),ui=ph.querySelector('.ui')")
    return pp.shell(title, desc, "praxis", ld, CSS, body(depth_html), js + JS + LAND_JS + FILM_JS)
