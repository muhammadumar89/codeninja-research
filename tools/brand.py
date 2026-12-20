"""Shared brand pieces for the site: the CodeNinja logo (parent site mark, white wordmark for the
dark pages) and the beta access form. The form composes an email to hello@codeninjaconsulting.com,
CodeNinja's inbound address; nothing is stored or sent by this static site.
"""
PARENT = "https://codeninjaconsulting.com"
INBOX = "hello@codeninjaconsulting.com"
# Praxis is live on its own subdomain (7 Oct 2026). Links only: the site never calls or embeds the app.
APP = "https://app.codeatoms.ai/"
SIGNUP = "https://app.codeatoms.ai/signup"
SIGNIN = "https://app.codeatoms.ai/signin"
# Inbound (Umar, 14 Oct 2026): anyone who wants to talk goes to /contact/, never to the Praxis signup and never to
# codeninjaconsulting.com. The form posts to a Lambda (codeninja-launch/infra/contact_lambda) that emails INBOX via SES.
CONTACT = "https://codeatoms.ai/contact/"
CONTACT_API = "https://lcll5vyvjrrxp36bihshi3bqoy0sccmd.lambda-url.us-east-1.on.aws/"
COMMERCIAL = CONTACT
FREE = "Unlock free access"
TALK = "Talk to us"  # Umar, 14 Oct 2026: the buyer door sits beside the engineer door on every page
REQUEST = "Free developer access, private by default, your name on the document. Every account is approved by CodeNinja, usually within a day."
LOGO = '<svg role="img" aria-label="CodeNinja" class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 223 34" fill="none"><path fill-rule="evenodd" clip-rule="evenodd" d="M7.95375 17.2038L24.2351 22.5743L27.8041 33.0773L0 22.1664V12.0712L27.8721 0.922363L24.2351 11.6633L7.95375 17.2038ZM51.3942 17.2037L35.1128 11.6972L31.6118 0.990234L59.348 12.0711V22.1663L31.6798 33.0092L35.1128 22.5402L51.3942 17.2037Z" fill="#E31E30"></path><path d="M70.8394 22.8223V10.5735C70.8394 9.18758 71.2631 8.07586 72.1106 7.23833C72.9581 6.39083 74.0648 5.96709 75.4308 5.96709H85.3764V8.88347L84.0005 10.2594H77.2704C76.044 10.2594 75.4308 10.8726 75.4308 12.099V21.2819C75.4308 22.5082 76.044 23.1214 77.2704 23.1214H85.3764V27.4138H75.4308C74.0648 27.4138 72.9581 26.995 72.1106 26.1575C71.2631 25.3199 70.8394 24.2082 70.8394 22.8223Z" fill="#FFFFFF"></path><path d="M93.9611 23.4355H97.4757C98.7021 23.4355 99.3153 22.8223 99.3153 21.5959V11.7999C99.3153 10.5735 98.7021 9.96029 97.4757 9.96029H93.9611C92.7347 9.96029 92.1215 10.5735 92.1215 11.7999V21.5959C92.1215 22.8223 92.7347 23.4355 93.9611 23.4355ZM87.5301 23.1214V10.2594C87.5301 8.8735 87.9538 7.76179 88.8013 6.92426C89.6488 6.08673 90.7555 5.66797 92.1215 5.66797H99.3153C100.701 5.66797 101.813 6.08673 102.65 6.92426C103.488 7.76179 103.907 8.8735 103.907 10.2594V23.1214C103.907 24.5073 103.488 25.6191 102.65 26.4566C101.813 27.2941 100.701 27.7129 99.3153 27.7129H92.1215C90.7555 27.7129 89.6488 27.2941 88.8013 26.4566C87.9538 25.6191 87.5301 24.5073 87.5301 23.1214Z" fill="#FFFFFF"></path><path d="M107.571 27.4138V5.96709H119.057C120.443 5.96709 121.555 6.38585 122.392 7.22338C123.23 8.0609 123.648 9.17761 123.648 10.5735V22.8223C123.648 24.2082 123.23 25.3199 122.392 26.1575C121.555 26.995 120.443 27.4138 119.057 27.4138H107.571ZM112.162 23.1214H117.217C118.444 23.1214 119.057 22.5082 119.057 21.2819V12.099C119.057 10.8726 118.444 10.2594 117.217 10.2594H112.162V23.1214Z" fill="#FFFFFF"></path><path d="M127.313 27.4138V5.96709H141.251V8.88347L139.875 10.2594H131.904V14.5517H138.185V18.6795H131.904V23.1214H141.251V27.4138H127.313Z" fill="#FFFFFF"></path><path d="M144.302 27.4138V5.96709H149.357L156.551 19.4573H156.716L156.252 15.6286V5.96709H160.844V27.4138H155.789L148.595 13.9385H148.445L148.894 17.7672V27.4138H144.302Z" fill="#FFFFFF"></path><path d="M164.822 27.4138V5.96709H169.413V27.4138H164.822Z" fill="#FFFFFF"></path><path d="M173.406 27.4138V5.96709H178.462L185.655 19.4573H185.82L185.356 15.6286V5.96709H189.948V27.4138H184.893L177.699 13.9385H177.549L177.998 17.7672V27.4138H173.406Z" fill="#FFFFFF"></path><path d="M192.236 27.7129V23.4355H196.992C198.218 23.4355 198.831 22.8223 198.831 21.5959V5.96709H203.423V23.1214C203.423 24.5073 202.999 25.6191 202.152 26.4566C201.304 27.2941 200.197 27.7129 198.831 27.7129H192.236Z" fill="#FFFFFF"></path><path d="M211.514 19.1432H216.405L214.116 10.1099H213.802L211.514 19.1432ZM204.918 27.4138V25.2751L211.05 5.96709H216.868L223 25.2751V27.4138H218.558L217.481 23.1214H210.437L209.36 27.4138H204.918Z" fill="#FFFFFF"></path></svg>\n'

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&family=Geist+Mono:wght@400&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap" rel="stylesheet">')

# Shared visual language: one grotesk at 300/400, a mono for tiny labels, a serif for statements.
# Dark full-bleed film sections alternate with light paper sections; red is an accent only.
CSS = """:root{--sans:"Inter Tight","Helvetica Neue",Arial,sans-serif;--mono:"Geist Mono","IBM Plex Mono",ui-monospace,Menlo,monospace;--serif:"Newsreader","Source Serif 4",Georgia,serif;
--night:#0B0C10;--night2:#121319;--on-dark:#F2F2F0;--muted-d:#A3A6AE;--rule-d:rgba(255,255,255,.14);
--paper:#F5F5F3;--paper2:#EFEFEF;--ink:#1E1F2B;--muted-l:#666874;--rule-l:rgba(30,31,43,.14);--red:#E31E30;--gutter:40px;--max:1280px}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--night);color:var(--on-dark);font:400 16px/1.6 var(--sans);-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;overflow-x:hidden}
a{color:inherit}h1,h2,h3,p,li{overflow-wrap:break-word}:focus-visible{outline:1px solid var(--red);outline-offset:3px}
.mono,.eyebrow{font-family:var(--mono);font-size:11px;font-weight:400;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-d);line-height:1.5}
.logo{height:20px;width:auto;display:block}a.brand{display:flex;align-items:center;gap:10px;text-decoration:none;flex:none}
a.brand span.atoms{font-family:var(--sans);font-weight:700;font-size:21px;line-height:20px;letter-spacing:-.01em;color:#D9C3A3;margin-left:-2px}a.brand .flags{display:flex;align-items:center;gap:4px;margin-left:4px}a.brand .flags img{display:block;width:15px;height:11px;border-radius:1.5px;box-shadow:0 0 0 .5px rgba(255,255,255,.28);object-fit:cover}
.vh{position:absolute!important;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap;border:0}
/* header */
.topwrap{position:fixed;top:0;left:0;right:0;z-index:20}
.annbar{display:flex;align-items:center;justify-content:center;gap:7px;padding:13px 16px;background:#07080B;border-bottom:1px solid var(--rule-d);color:rgba(242,242,240,.9);font:400 14px/1.35 var(--sans);letter-spacing:-.005em;text-decoration:none;text-align:center}
.annbar b{font-weight:400;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px;color:#fff}
.annbar i{font-style:normal;transition:transform .2s}.annbar:hover i{transform:translateX(3px)}.annbar:hover{color:#fff}
header.top{position:relative;z-index:1;display:flex;align-items:center;gap:28px;padding:18px var(--gutter);background:rgba(11,12,16,.94);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--rule-d);transition:background .3s,border-color .3s}
html.js header.top:not(.solid):not(.open){background:transparent;border-bottom-color:transparent;backdrop-filter:none;-webkit-backdrop-filter:none}
header.top nav.links{display:flex;gap:30px;margin-left:auto;align-items:center}header.top nav.links a,header.top nav.links button.tab{font:400 13.5px/1.2 var(--sans);text-decoration:none;color:rgba(242,242,240,.78);letter-spacing:-.005em}header.top nav.links a:hover,header.top nav.links button.tab:hover{color:#fff}header.top .grp{position:relative}header.top button.tab{display:inline-flex;align-items:center;gap:6px;background:none;border:0;padding:0;cursor:pointer}header.top button.tab svg{width:9px;height:6px;opacity:.7;transition:transform .18s}header.top .grp.open button.tab svg{transform:rotate(180deg)}header.top .menu{display:none;position:absolute;top:calc(100% + 14px);left:-18px;min-width:230px;flex-direction:column;background:rgba(11,12,16,.98);border:1px solid var(--rule-d);padding:6px 0;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}header.top .grp.open .menu,header.top .grp:hover .menu,header.top .grp:focus-within .menu{display:flex}header.top .menu a{padding:10px 18px;white-space:nowrap}header.top .menu a:hover{background:rgba(255,255,255,.06);color:#fff}header.top .grp::after{content:"";position:absolute;left:0;right:0;top:100%;height:16px}
header.top .acts{display:flex;align-items:center;gap:14px}header.top .acts a.signin{font-size:13.5px;color:rgba(242,242,240,.78);text-decoration:none}header.top .acts a.signin:hover{color:#fff}header.top nav.links a.m-only{display:none}.join .cta{margin-top:24px}.join p.fallback{margin-top:18px;font-size:13.5px;color:var(--muted-d)}.join p.fallback a{color:inherit}
.btn-white{display:inline-flex;align-items:center;background:#fff;color:#111218;border:1px solid #fff;border-radius:0;padding:9px 16px;font:400 13.5px/1.2 var(--sans);text-decoration:none;white-space:nowrap;transition:background .2s}.btn-white:hover{background:#E6E6E3}
.btn-line{display:inline-flex;align-items:center;background:transparent;color:#fff;border:1px solid rgba(255,255,255,.55);border-radius:0;padding:9px 16px;font:400 13.5px/1.2 var(--sans);text-decoration:none;white-space:nowrap;transition:border-color .2s}.btn-line:hover{border-color:#fff}
.menu-btn{display:none;background:transparent;border:1px solid var(--rule-d);color:var(--on-dark);width:38px;height:36px;padding:0;cursor:pointer;border-radius:0}
.menu-btn i{display:block;width:16px;height:1px;background:currentColor;margin:4px auto}
/* buttons */
.btn{display:inline-flex;align-items:center;gap:10px;padding:12px 20px;border:1px solid var(--rule-d);border-radius:0;text-decoration:none;font:400 14px/1.2 var(--sans);color:var(--on-dark);background:transparent;transition:background .2s,border-color .2s}
.btn:hover{border-color:currentColor}.btn.solid{background:var(--on-dark);color:var(--night);border-color:var(--on-dark)}
.light .btn{color:var(--ink);border-color:var(--rule-l)}.light .btn:hover{border-color:var(--ink)}.light .btn.solid{background:var(--ink);color:var(--paper);border-color:var(--ink)}.light .btn.solid:hover{background:#000}
.cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:32px}
/* film sections: full-bleed video, always dark */
section.film{position:relative;min-height:92vh;display:flex;align-items:flex-end;overflow:hidden;background:var(--night);color:var(--on-dark)}
section.film video,section.film img.poster{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}
section.film::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(11,12,16,.45) 0%,rgba(11,12,16,.25) 40%,rgba(11,12,16,.88) 100%)}
section.film .inner{position:relative;z-index:2;max-width:var(--max);width:100%;margin:0 auto;padding:0 var(--gutter) 80px}
section.film.hero{min-height:100vh;min-height:100svh;align-items:center;justify-content:center;text-align:center}
section.film.hero::after{background:radial-gradient(ellipse at center,rgba(11,12,16,.35) 0%,rgba(11,12,16,.6) 100%),linear-gradient(180deg,rgba(11,12,16,.4),rgba(11,12,16,.15) 40%,rgba(11,12,16,.7))}
section.film.hero.bright::after{background:linear-gradient(180deg,rgba(11,12,16,.42) 0%,rgba(11,12,16,.06) 26%,rgba(11,12,16,.06) 64%,rgba(11,12,16,.5) 100%),radial-gradient(ellipse 60% 45% at center,rgba(11,12,16,.32) 0%,rgba(11,12,16,0) 100%)}section.film.hero.bright h1,section.film.hero.bright .mono{text-shadow:0 2px 24px rgba(0,0,0,.45)}
section.film.hero .inner{padding:150px var(--gutter) 140px;display:flex;flex-direction:column;align-items:center}
section.film.hero h1{margin:.35em auto 0;max-width:14ch}section.film.hero h1.prod{font-size:clamp(38px,5.6vw,80px);line-height:1.02;letter-spacing:-.032em;max-width:19ch}section.film.hero h1.lite{font-weight:200;font-size:clamp(40px,5.6vw,84px);line-height:1.04;letter-spacing:-.02em;max-width:20ch}
a.scroll{position:absolute;z-index:3;left:50%;bottom:36px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:10px;text-decoration:none;font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:rgba(242,242,240,.75);white-space:nowrap}
a.scroll svg{width:14px;height:14px;animation:nudge 2.4s ease-in-out infinite}@keyframes nudge{0%,100%{transform:translateY(0)}50%{transform:translateY(5px)}}
h1{font-family:var(--sans);font-weight:300;font-size:clamp(44px,7.2vw,108px);line-height:1;letter-spacing:-.035em;margin:.25em 0 .3em}
h2{font-family:var(--sans);font-weight:400;font-size:clamp(32px,4.4vw,60px);line-height:1.04;letter-spacing:-.03em;margin:.3em 0 .4em;max-width:18ch}
.lede{font-size:clamp(16px,1.5vw,19px);line-height:1.55;max-width:52ch;color:rgba(242,242,240,.82);font-weight:400;letter-spacing:-.005em}
/* light sections */
.light{background:var(--paper);color:var(--ink)}.light.alt{background:var(--paper2)}.light .mono,.light .eyebrow{color:var(--muted-l)}.light .lede{color:var(--muted-l)}
.rule{border-top:1px solid var(--rule-l)}
/* access form */
form.access{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:8px}
form.access label{display:flex;flex-direction:column;gap:8px;font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted-d)}
form.access .full{grid-column:1/-1}
form.access input,form.access select,form.access textarea{font:400 15px/1.4 var(--sans);color:var(--on-dark);background:rgba(11,12,16,.55);border:1px solid var(--rule-d);border-radius:0;padding:12px 13px;text-transform:none;letter-spacing:0;width:100%;-webkit-appearance:none;appearance:none}
form.access select{background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-position:calc(100% - 18px) 50%,calc(100% - 13px) 50%;background-size:5px 5px;background-repeat:no-repeat;padding-right:34px}
form.access textarea{min-height:120px;resize:vertical}form.access input:focus,form.access select:focus,form.access textarea:focus{outline:none;border-color:var(--red)}
form.access select option{background:var(--night2);color:var(--on-dark)}
form.access button{font:400 14px/1.2 var(--sans);padding:13px 22px;border:1px solid var(--red);border-radius:0;cursor:pointer;justify-self:start;background:var(--red);color:#fff;transition:background .2s}form.access button:hover{background:#c81a2a}
form.access .hp{position:absolute;left:-9999px}form.access button:disabled{opacity:.6;cursor:wait}form.access p.status{grid-column:1/-1;margin:0;font-size:14px;color:#ff8a94;min-height:0}
.sent{border-top:1px solid var(--rule-d);padding-top:24px}.sent h3{font-weight:300;font-size:clamp(22px,2.4vw,30px);line-height:1.2;letter-spacing:-.02em;margin:10px 0 12px}.sent p{color:var(--muted-d);margin:0}form.access p.note{grid-column:1/-1;margin:0;font-size:13px;line-height:1.55;color:var(--muted-d)}
/* footer */
footer.site{background:var(--night);color:var(--muted-d);border-top:1px solid var(--rule-d);padding:56px var(--gutter) 48px;font-size:13px}
footer.site .wrapf{max-width:var(--max);margin:0 auto;display:flex;gap:24px 40px;flex-wrap:wrap;justify-content:space-between;align-items:flex-start}
footer.site .wrapf>span{max-width:46ch}footer.site .flinks{max-width:none}footer.site .flinks a{color:var(--on-dark);text-decoration:none}footer.site .flinks a:hover{text-decoration:underline}
header.top nav.links a,header.top nav.links button.tab,header.top .acts a{white-space:nowrap}@media (max-width:1180px){header.top nav.links{gap:22px}}@media (max-width:1060px){header.top nav.links{gap:16px}header.top nav.links a,header.top nav.links button.tab{font-size:13.5px}}@media (max-width:1000px){a.brand .flags{display:none}header.top .acts{gap:14px}}@media (max-width:900px){header.top nav.links{gap:12px}header.top nav.links a,header.top nav.links button.tab{font-size:13px}header.top .acts a.signin{display:none}}
@media (max-width:640px){.annbar{padding:10px 14px;font-size:12.5px;gap:6px}.annbar .full{display:none}}
@media (max-width:820px){:root{--gutter:16px}
header.top{padding:14px var(--gutter);gap:12px}header.top .acts{margin-left:auto}.logo{height:18px}a.brand span.atoms{font-size:17.5px;line-height:18px}
.menu-btn{display:block;flex:none}.btn-white{padding:8px 10px;font-size:12.5px}header.top .acts{gap:8px}@media (max-width:420px){.logo{height:15px}a.brand{gap:7px}a.brand .flags{gap:3px;margin-left:2px}a.brand .flags img{width:12px;height:9px}a.brand span.atoms{font-size:15px;line-height:15px}.btn-white{padding:7px 9px;font-size:12px}header.top{gap:8px}}
html.js header.top nav.links{display:none}header.top .acts a.signin,header.top .acts a.btn-line{display:none}header.top nav.links a.m-only{display:block}
header.top nav.links{position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:stretch;text-align:left;gap:0;margin:0;background:#0B0C10;max-height:calc(100vh - 64px);overflow-y:auto;border-bottom:1px solid var(--rule-d);padding:6px var(--gutter) 14px}
html.js header.top.open nav.links{display:flex}header.top nav.links a{padding:13px 0;border-bottom:1px solid var(--rule-d);font-size:16px}header.top nav.links a:last-child{border-bottom:none}header.top nav.links .grp{position:static;display:block}header.top nav.links button.tab{width:100%;justify-content:space-between;padding:13px 0;border-bottom:1px solid var(--rule-d);font-size:16px;text-align:left;color:#F2F2F0}header.top nav.links .menu{display:none;position:static;min-width:0;border:0;padding:4px 0 8px 16px;background:none;flex-direction:column}header.top nav.links .grp.open .menu{display:flex}header.top nav.links .grp:hover .menu{display:none}header.top nav.links .grp.open:hover .menu{display:flex}header.top nav.links .grp:focus-within .menu{display:none}header.top nav.links .grp.open:focus-within .menu{display:flex}header.top nav.links .grp.open button.tab{border-bottom-color:transparent}header.top nav.links .menu a{padding:10px 0;border-bottom:none;font-size:15px;color:rgba(242,242,240,.66)}header.top .grp::after{display:none}
html:not(.js) header.top{flex-wrap:wrap}html:not(.js) header.top nav.links{position:static;order:3;width:100%;flex-direction:row;flex-wrap:wrap;gap:14px;padding:6px 0 0;background:none;border:none}html:not(.js) header.top nav.links a{padding:0;border:none;font-size:13px}html:not(.js) header.top nav.links .menu{display:flex;position:static;flex-direction:row;flex-wrap:wrap;gap:14px;border:0;padding:0;background:none;min-width:0}html:not(.js) header.top nav.links .menu a{padding:0;font-size:13px}html:not(.js) header.top button.tab{display:none}html:not(.js) .menu-btn{display:none}
form.access{grid-template-columns:1fr}section.film{min-height:82vh}section.film .inner{padding:0 var(--gutter) 56px}section.film.hero .inner{padding:110px var(--gutter) 120px}
footer.site{padding:40px var(--gutter)}footer.site .wrapf{flex-direction:column;align-items:stretch;gap:18px}footer.site .wrapf>span{max-width:none}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}section.film video{display:none}a.scroll svg{animation:none}}"""

# Header scroll state, mobile menu, and play-on-visible for every film video (paused off screen).
SCRIPT = """<script>(function(){var h=document.querySelector('header.top');if(h){var s=function(){h.classList.toggle('solid',window.scrollY>40)};s();addEventListener('scroll',s,{passive:true});
h.querySelectorAll('.grp').forEach(function(g){var t=g.querySelector('button.tab');if(!t)return;
t.addEventListener('click',function(e){e.stopPropagation();var o=!g.classList.contains('open');
h.querySelectorAll('.grp').forEach(function(x){x.classList.remove('open');var y=x.querySelector('button.tab');if(y)y.setAttribute('aria-expanded','false')});
g.classList.toggle('open',o);t.setAttribute('aria-expanded',o?'true':'false')})});
document.addEventListener('click',function(){h.querySelectorAll('.grp.open').forEach(function(g){g.classList.remove('open');var t=g.querySelector('button.tab');if(t)t.setAttribute('aria-expanded','false')})});
document.addEventListener('keydown',function(e){if(e.key==='Escape')h.querySelectorAll('.grp.open').forEach(function(g){g.classList.remove('open');var t=g.querySelector('button.tab');if(t)t.setAttribute('aria-expanded','false')})});
var b=h.querySelector('.menu-btn');if(b){b.addEventListener('click',function(){var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false')});h.querySelectorAll('nav.links a').forEach(function(a){a.addEventListener('click',function(){h.classList.remove('open');b.setAttribute('aria-expanded','false')})})}}
if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){v.preload='auto';var p=v.play();if(p&&p.catch)p.catch(function(){})}else{v.pause()}})},{threshold:0.15});document.querySelectorAll('section.film video').forEach(function(v){io.observe(v)})})();</script>"""

JS_FLAG = "<script>document.documentElement.classList.add('js')</script>"


def nav(base=""):
    """The canonical header, four tabs (Umar, 9 Oct 2026: a clean bar, never a line of buttons).
    base is "" for the home page (relative links) or "https://codeatoms.ai/" for every other page.
    An item is (label, href) for a direct tab or (label, [(label, href), ...]) for a tab that opens."""
    b = base
    return [
        ("Platform", [("Praxis", f"{b}praxis/"), ("Hyper Ontology", f"{b}hyper-ontology/"), ("Hyper Pragma", f"{b}hyper-pragma/"), ("Hyper Engram", f"{b}hyper-engram/"), ("PADI", f"{b}padi/")]),
        ("Research", [("Reference architectures", f"{b}#research"), ("Sectors", f"{b}sectors/"),
                      ("Dataset", f"{b}#data"), ("Blog", f"{b}blog/"), ("Memos", f"{b}memos/"),
                      ("Agentic Memory Architecture", f"{b}agentic-memory-architecture/")]),
        ("Co-build", f"{b}co-build/"),
        ("Developers", f"{b}developer/"),
        ("Infinity Founders", f"{b}infinity-founders/"),  # Umar, 26 Nov 2026: founders build FDE companies on CodeNinja Atoms
        ("About", f"{b}about/"),  # Umar, 20 Nov 2026: About moves from the footer to the header
    ]


def nav_flat(base=""):
    """The four destinations for a strip that cannot open a menu (the bar on a design page)."""
    b = base
    return [("Research", f"{b}#research"), ("Praxis", f"{b}praxis/"), ("Co-build", f"{b}co-build/"), ("Developers", f"{b}developer/"), ("Infinity Founders", f"{b}infinity-founders/"), ("About", f"{b}about/")]


def announce():
    """The site wide bar above the header, carrying the newest memo. Palantir style: one
    sentence, the title underlined. Returns '' when there is no memo to announce."""
    try:
        import memos
        b = memos.banner()
    except Exception:
        b = None
    if not b:
        return ""
    before, title, after, href = b
    return (f'<a class="annbar" href="{href}"><span class="full">{before}</span><b>{title}</b>'
            f'<span class="full">{after}</span><i aria-hidden="true">\u2192</i></a>')


def header(home, links=None, access="#access"):
    # Umar, 20 Nov 2026: no "Unlock free access" in the header; Sign in + Talk to us only.
    """Fixed header: logo left, four tabs, white rectangular access button.
    links defaults to the canonical nav; an item whose href is a list becomes a tab that opens."""
    if links is None:
        links = nav("" if home in ("./", "/", "") else home.rstrip("/") + "/")
    out = []
    for i, (label, href) in enumerate(links):
        if isinstance(href, (list, tuple)):
            items = "".join(f'<a href="{h}">{t}</a>' for t, h in href)
            out.append(f'<div class="grp"><button type="button" class="tab" aria-expanded="false" aria-controls="m{i}">{label}'
                       f'<svg viewBox="0 0 10 6" aria-hidden="true"><path d="M1 1l4 4 4-4" stroke="currentColor" fill="none" stroke-width="1.2"/></svg>'
                       f'</button><div class="menu" id="m{i}">{items}</div></div>')
        else:
            out.append(f'<a class="tab" href="{href}">{label}</a>')
    nav_html = "".join(out) + f'<a class="m-only" href="{SIGNIN}">Sign in</a>'
    return (f'<div class="topwrap">{announce()}<header class="top">{header_brand(home)}<nav class="links" id="site-nav" aria-label="Primary">{nav_html}</nav>'
            f'<div class="acts"><a class="signin" href="{SIGNIN}">Sign in</a><a class="btn-white" href="{CONTACT}">{TALK}</a>'
            f'<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><i></i><i></i></button></div></header></div>')


# Where CodeNinja Atoms publishes (Umar, 20 Nov 2026). YouTube is the company channel; X and LinkedIn are Muhammad Umar's own accounts.
SOCIAL = (("YouTube", "https://www.youtube.com/@codeninjaatoms"), ("X", "https://x.com/Umargik"),
          ("LinkedIn", "https://www.linkedin.com/in/muhammadumargiki/"))
IDENTITY = "A Middle Eastern American sovereign AI company for air gapped physical AI operations."


def footer_links(base=""):
    """The site map footer: labelled columns, one per kind of page (Umar, 26 Oct 2026: arranged, never one jumbled line).
    Sectors are read from the built /sectors/ folders, so a new sector page joins the footer by itself.
    The <nav class="flinks"> wrapper is what rd_keywords.tiera strips before counting term use; keep the class."""
    b = base
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent / "sectors"
    secs = sorted(q.parent.name for q in root.glob("*/index.html")) if root.exists() else []
    sname = lambda slug: (lambda t: t[:1].upper() + t[1:])(slug.replace("-and-", " and ").replace("-", " "))
    cols = [
        ("Platform", [("Praxis", f"{b}praxis/"), ("Hyper Ontology", f"{b}hyper-ontology/"), ("Hyper Pragma", f"{b}hyper-pragma/"), ("Hyper Engram", f"{b}hyper-engram/"), ("PADI", f"{b}padi/"),
                      ("Developers", f"{b}developer/"), ("Agentic Memory Architecture", f"{b}agentic-memory-architecture/")]),
        ("Collections", [("Sovereign AI reference architectures", f"{b}sovereign-ai-reference-architectures/"),
                         ("Industrial ontology examples", f"{b}industrial-ontology-examples/"),
                         ("Industrial AI reference architecture", f"{b}industrial-ai-reference-architecture/"),
                         ("Physical AI system design", f"{b}physical-ai-system-design/"),
                         ("Self-improving AI system", f"{b}self-improving-ai-system/"),
                         ("Industrial data ontology", f"{b}industrial-data-ontology/"),
                         ("Sovereign AI architecture", f"{b}sovereign-ai-architecture/")]),
        ("Sectors", [(sname(x), f"{b}sectors/{x}/") for x in secs] + [("All sectors", f"{b}sectors/")]),
        ("Research", [("Physical AI", f"{b}physical-ai/"), ("Industrial AI", f"{b}industrial-ai/"), ("Ontologies", f"{b}ontologies/"),
                      ("Self-improving systems", f"{b}self-improving-systems/"),  # owned keyword pages (Umar, 13 Nov 2026)
                      ("Air gapped AI", f"{b}air-gapped-ai/"),  # ep71 move, 9 Dec 2026
                      ("Reference architectures", f"{b}#research"), ("Dataset", f"{b}#data"), ("Blog", f"{b}blog/"), ("Memos", f"{b}memos/")]),
        ("Company", [("About", f"{b}about/"), ("Infinity Founders", f"{b}infinity-founders/"), ("Co-build", f"{b}co-build/"), ("Partners", f"{b}partners/"), ("Contact", f"{b}contact/"), ("CodeNinja", PARENT)]),
        ("Follow", list(SOCIAL)),  # Umar, 20 Nov 2026: the site links back to the films and the channels
    ]
    css = ("<style>nav.flinks{flex:1 1 100%;width:100%;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:32px 28px;margin:40px 0 32px;padding-top:32px;border-top:1px solid rgba(255,255,255,.14);"
           "font:400 14px/1.45 'Inter Tight','Helvetica Neue',Arial,sans-serif;text-align:left}"
           "nav.flinks h3{margin:0 0 14px;font:500 11px/1.2 ui-monospace,'SFMono-Regular',Menlo,monospace;letter-spacing:.08em;text-transform:uppercase;color:#8B8E97;border:0;padding:0}"
           "nav.flinks ul{list-style:none;margin:0;padding:0;display:block;grid-template-columns:none}nav.flinks>div{min-width:0}nav.flinks li{margin:0 0 9px;padding:0;border:0;display:block}"
           "nav.flinks a{color:#F2F2F0;text-decoration:none}nav.flinks a:hover{text-decoration:underline}"
           "@media (max-width:960px){nav.flinks{grid-template-columns:repeat(3,minmax(0,1fr))}}"
           "@media (max-width:560px){nav.flinks{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 20px}}</style>")
    body = "".join(f'<div><h3>{h}</h3><ul>' + "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in items) + "</ul></div>" for h, items in cols)
    return f'<nav class="flinks" aria-label="Site map">{css}{body}</nav>'


ARROW = '<svg viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M7 1v11M2 7.5 7 12.5 12 7.5" stroke="currentColor" stroke-width="1"/></svg>'


FLAGS = (("us", "United States"), ("sa", "Saudi Arabia"), ("pk", "Pakistan"))  # Umar, 18 Oct 2026: where CodeNinja works


def header_brand(home):
    flags = "".join(f'<img src="{home}assets/flags/{c}.svg" alt="{n}" title="{n}" width="15" height="11">' for c, n in FLAGS)
    return f'<a class="brand" href="{home}" aria-label="CodeNinja Atoms home">{LOGO}<span class="atoms"><span class="vh">CodeNinja </span>Atoms</span><span class="flags">{flags}</span></a>'


def form(product="both"):
    sel = lambda v: " selected" if v == product else ""
    return f"""<form class="access" id="access-form" action="mailto:{INBOX}" method="post" enctype="text/plain">
<label>Name<input name="fullname" required autocomplete="name"></label>
<label>Work email<input name="email" type="email" required autocomplete="email"></label>
<label>Organization<input name="org" required autocomplete="organization"></label>
<label>Interested in<select name="product"><option value="Praxis"{sel("Praxis")}>Praxis</option><option value="Hyper Ontology"{sel("Hyper Ontology")}>Hyper Ontology</option><option value="Praxis and Hyper Ontology"{sel("both")}>Both (recommended)</option></select></label>
<label class="full">The operation you want to design or make living<textarea name="usecase" placeholder="For example: predict truck turn time at a container terminal, or stand up an ontology over our maintenance and ERP systems"></textarea></label>
<input class="hp" name="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<button type="submit">Join the Praxis beta</button>
<p class="note">Opens your email app with the request addressed to {INBOX}; nothing is stored on this site. Prefer a form? Use our <a href="{CONTACT}">contact page</a>.</p>
</form>
<script>(function(){{var f=document.getElementById('access-form');if(!f)return;f.addEventListener('submit',function(e){{e.preventDefault();if(f.hp.value)return;
var p=f.product.value,b='Name: '+f.fullname.value+'\\nEmail: '+f.email.value+'\\nOrganization: '+f.org.value+'\\nInterested in: '+p+'\\n\\nOperation:\\n'+f.usecase.value+'\\n\\n(Sent from CodeNinja Research: '+location.href+')';
location.href='mailto:{INBOX}?subject='+encodeURIComponent('Praxis beta: '+p+' ('+f.org.value+')')+'&body='+encodeURIComponent(b);}});}})();</script>"""


def access_block(note="Having trouble?", subject="Praxis"):
    """Unlock free access: the signup button, the commercial team, sign in, the approval wording, and an email fallback
    while the app's email provider is in sandbox (remove the fallback when Umar says mail is live)."""
    return (f'<div class="join"><p class="lede">{REQUEST}</p><div class="cta"><a class="btn solid" href="{SIGNUP}">{FREE}</a>'
            f'<a class="btn" href="{COMMERCIAL}">{TALK}</a><a class="btn" href="{SIGNIN}">Sign in</a></div>'
            f'<p class="fallback">{note} <a href="{CONTACT}">Contact us</a>.</p></div>')


# A second hidden field on every form (rd_moves c3c1afa8, ep82): kept off screen by .hp (never display:none, which some
# bots skip). A person never fills it; when it comes back filled, post_script sends nothing, fires no generate_lead event,
# and shows the same thanks a person would see, so the bot learns nothing.
HONEYPOT = '<input class="hp" type="text" name="company_site" tabindex="-1" autocomplete="off" aria-hidden="true">'


def post_script(form_id, fields_js, sent=None):
    """Submit a form.access to CONTACT_API and answer on the page. fields_js is a JS object literal over `f`
    (the form) giving name, email, company, role and message. The hidden `website` field and the time on the
    page let the Lambda drop bots; a failure names INBOX so nobody is left without a way through.
    sent, when given, is the HTML shown after a successful send (plain text only, no quotes needed escaping)."""
    sent_js = ("'" + sent.replace("\\", "\\\\").replace("'", "\\'") + "'") if sent else (
        "'<div class=\"sent\"><p class=\"eyebrow\">Received</p><h3>Thank you. Your message is with the CodeNinja team.</h3>"
        "<p>A person reads every request and replies by email to '+d.email.replace(/[<>&\"]/g,'')+'.</p></div>'")
    return f"""<script>(function(){{var f=document.getElementById('{form_id}');if(!f)return;var t0=Date.now(),s=f.querySelector('.status'),b=f.querySelector('button[type=submit]');
f.addEventListener('submit',function(e){{e.preventDefault();var d={fields_js};d.website=f.website?f.website.value:'';d.elapsed=Date.now()-t0;d.page=location.href;
if(f.company_site&&f.company_site.value){{f.outerHTML={sent_js};return}}
b.disabled=true;b.textContent='Sending';s.textContent='';
fetch('{CONTACT_API}',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify(d)}}).then(function(r){{return r.json()}}).then(function(j){{
if(j.ok){{try{{if(window.gtag)gtag('event','generate_lead',{{form_id:'{form_id}',page_path:location.pathname}})}}catch(x){{}}f.outerHTML={sent_js};return}}
s.textContent=j.error||'Something went wrong. Please email {INBOX}.';b.disabled=false;b.textContent=b.dataset.label}})
.catch(function(){{s.textContent='We could not send your message. Please email {INBOX}.';b.disabled=false;b.textContent=b.dataset.label}})}});}})();</script>"""


def footer_brand(home):
    return f'<a class="brand" href="{home}" aria-label="CodeNinja Atoms">{LOGO}<span class="atoms"><span class="vh">CodeNinja </span>Atoms</span></a>'
