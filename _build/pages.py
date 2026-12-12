"""Build the One Immigration Solutions concept site (no dependencies).

    python3 _build/pages.py && python3 _build/fonts.py

English at /, Simplified Chinese at /sc/, Traditional Chinese (Hong Kong usage) at /zh/.
Every string is written as L(english, simplified[, traditional]). When the traditional text is left
out it is converted from the simplified with OpenCC (s2hk) and stored in _build/zh_cache.json, so
the build still runs without OpenCC once the cache exists.
"""
import json
import os
import re

BUILD = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BUILD)
V = "6"  # cache-bust: bump on every CSS/JS change

# ------------------------------------------------------------------ facts
# Source: oneimmigrationsolutions.com (home, about-us, contact-us, free-consultation-uk-visa,
# visa-application-checking-service, reviews and the visa pages), read 12 Dec 2026.
PHONE = "0141 332 8181"
TEL = "+441413328181"
WA_SHOW = "+44 7788 882290"
WA = "447788882290"
EMAIL = "jac@oneimmigrationsolutions.com"
IAA = "F201700020"
ADDR = "Suite 1, 60 St Enoch Square, Glasgow G1 4AG"
W3W = "radio.timing.class"
BOOK = "https://live.vcita.com/site/oneimmigration/online-scheduling?service=5byeuh423azfufma"
OFFICIAL = "https://www.oneimmigrationsolutions.com/"
UXC = "https://ux-circles.com/professionals"
HOME = [-4.2558415, 55.8570258]  # 60 St Enoch Square (OpenStreetMap)
GMAPS = "https://www.google.com/maps/search/?api=1&query=60+St+Enoch+Square+Glasgow+G1+4AG"
BASE = "https://uxcircles.github.io/oneimmigration/"
ROUTES = json.load(open(os.path.join(BUILD, "routes.json")))

LANGS = {"en": ("", "en-GB"), "sc": ("sc/", "zh-Hans"), "zh": ("zh/", "zh-Hant-HK")}
LANG = "en"
PFX = ""

# ------------------------------------------------------------------ language helpers
CACHE_F = os.path.join(BUILD, "zh_cache.json")
CACHE = json.load(open(CACHE_F, encoding="utf-8")) if os.path.exists(CACHE_F) else {}
try:
    import opencc  # optional
    _CC = opencc.OpenCC("s2hk")
except Exception:  # noqa: BLE001
    _CC = None
HK_FIX = [("信息", "資訊"), ("预约", "預約"), ("面谈", "面談"), ("地鐵站", "地鐵站"), ("視頻", "影片"), ("網上", "網上"),
          ("账户", "帳戶"), ("賬戶", "帳戶"), ("打印", "列印"), ("回覆", "回覆"), ("簽證費", "簽證費")]


def T(sc):
    if sc in CACHE:
        return CACHE[sc]
    if _CC is None:
        raise SystemExit("OpenCC not installed and no cached conversion for: " + sc[:40])
    zh = _CC.convert(sc)
    for a, b in HK_FIX:
        zh = zh.replace(a, b)
    CACHE[sc] = zh
    return zh


def L(en, sc, zh=None):
    if LANG == "en":
        return en
    if LANG == "sc":
        return sc
    return zh if zh is not None else T(sc)


def zhlang():
    return LANGS[LANG][1]


# ------------------------------------------------------------------ pieces
PAGES = [
    ("services.html", ("Visas", "签证服务")),
    ("about.html", ("About &amp; reviews", "关于我们")),
    ("contact.html", ("Visit &amp; book", "预约及到访")),
]


def mark(cls="mark", size=40):
    return f'<img class="{cls}" src="{PFX}assets/img/mark.svg" width="{size}" height="{size}" alt="" aria-hidden="true">'


def ring_svg(cls="ring"):
    """The logo ring with its forward arrow, drawn inline so it can take the page colour."""
    return (f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
            '<circle cx="32" cy="32" r="26.5" fill="none" stroke="currentColor" stroke-width="9"/>'
            '<path d="M26.5 21.5v21l16-10.5z" class="tri"/></svg>')


def brand():
    sub = "" if LANG == "en" else f'<span class="brand-zh" lang="{zhlang()}">{L("", "英企国际")}</span>'
    return (f'{ring_svg("brand-ring")}<span class="brand-word" lang="en"><span class="b1">ne</span> '
            f'<span class="b2">Immigration</span> <span class="b3">Solutions</span></span>{sub}')


def rel(path_in_lang, lang):
    """Link from the current page to `path_in_lang` in language `lang`."""
    return PFX + LANGS[lang][0] + path_in_lang


def lang_links(slug, cls="langs"):
    s = "" if slug == "index.html" else slug
    names = {"en": ("English", "en"), "sc": ("简体", "zh-Hans"), "zh": ("繁體", "zh-Hant-HK")}
    out = []
    for k, (n, hl) in names.items():
        cur = ' aria-current="true"' if k == LANG else ""
        out.append(f'<a href="{rel(s, k)}" lang="{hl}" hreflang="{hl}"{cur}>{n}</a>')
    return f'<div class="{cls}">' + "".join(out) + "</div>"


def head(slug, title, desc):
    s = "" if slug == "index.html" else slug
    alts = "\n".join(f'<link rel="alternate" hreflang="{hl}" href="{BASE}{p}{s}">' for k, (p, hl) in LANGS.items())
    zhfont = {"sc": "noto-sans-sc", "zh": "noto-sans-tc"}.get(LANG)
    pre = f'<link rel="preload" href="{PFX}assets/fonts/{zhfont}-700.woff2" as="font" type="font/woff2" crossorigin>' if zhfont else \
        f'<link rel="preload" href="{PFX}assets/fonts/red-hat-display.woff2" as="font" type="font/woff2" crossorigin>'
    return f'''<!doctype html>
<html lang="{zhlang()}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
{alts}
<link rel="icon" type="image/svg+xml" href="{PFX}assets/img/mark.svg">
<link rel="icon" type="image/png" href="{PFX}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{PFX}assets/img/apple-touch-icon.png">
<meta name="theme-color" content="#0f1d2b">
<meta name="oi-root" content="{PFX}">
<meta name="oi-v" content="{V}">
<link rel="preload" href="{PFX}assets/fonts/atkinson-400.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="{PFX}assets/site.css?v={V}">
<script defer src="{PFX}assets/site.js?v={V}"></script>
</head>
'''


def concept_bar():
    biz = L("One Immigration Solutions", "英企国际", "英企國際")
    if LANG == "en":
        return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">Concept</span><span class="concept-long">Redesign concept. Not the <a href="{OFFICIAL}" target="_blank" rel="noopener">official {biz} website</a>.</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">Designed by </span><strong>UX CIRCLES</strong><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
  </div>
</div>'''
    if LANG == "sc":
        return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">概念</span><span class="concept-long">概念设计展示，并非<a href="{OFFICIAL}" target="_blank" rel="noopener">{biz}官方网站</a>。</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">设计：</span><strong>UX CIRCLES</strong><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
  </div>
</div>'''
    return f'''<div class="concept-bar" role="note">
  <div class="concept-inner">
    <p class="concept-text"><span class="concept-tag">概念</span><span class="concept-long">概念設計展示，並非<a href="{OFFICIAL}" target="_blank" rel="noopener">{biz}官方網站</a>。</span></p>
    <a class="concept-credit" href="{UXC}" target="_blank" rel="noopener"><span class="concept-by">設計：</span><strong>UX CIRCLES</strong><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
  </div>
</div>'''


def concept_note():
    if LANG == "en":
        return f'<p class="concept-note">Unofficial redesign concept by <a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'
    if LANG == "sc":
        return f'<p class="concept-note">非官方概念设计：<a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'
    return f'<p class="concept-note">非官方概念設計：<a href="{UXC}" target="_blank" rel="noopener">UX CIRCLES</a></p>'


def header(slug):
    home = rel("", LANG)
    links = "".join(
        f'<a href="{rel(h, LANG)}"{" aria-current=page" if h == slug else ""}>{L(*t)}</a>' for h, t in PAGES
    )
    return f'''<body class="lang-{LANG}">
<a class="skip" href="#main">{L("Skip to content", "跳至正文")}</a>
{concept_bar()}
<header class="head" id="top">
  <div class="wrap head-in">
    <a class="brand" href="{home}" aria-label="{L('One Immigration Solutions, home', '英企国际 One Immigration Solutions 主页')}">{brand()}</a>
    <nav class="nav" aria-label="{L('Main', '主菜单', '主選單')}">{links}</nav>
    {lang_links(slug, "langs head-langs")}
    <a class="btn btn-sm head-book" href="{BOOK}" target="_blank" rel="noopener">{L("Free consultation", "免费咨询")}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">{ring_svg("menu-ring")}<span>{L('Menu', '菜单', '選單')}</span></button>
  </div>
  <div class="menu" id="menu" hidden>
    <nav class="wrap" aria-label="{L('Menu', '菜单', '選單')}">
      <a href="{home}">{L('Home', '主页')}</a>
      {links}
      <a href="{BOOK}" target="_blank" rel="noopener">{L('Book a free consultation', '预约免费咨询')}</a>
      <a href="tel:{TEL}">{L('Call', '致电')} {PHONE}</a>
      {lang_links(slug, "langs menu-langs")}
    </nav>
  </div>
</header>
'''


def mobile_bar():
    return f'''<nav class="mbar" aria-label="{L('Quick contact', '快速联系', '快速聯絡')}">
  <a href="tel:{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>{L('Call', '致电')}</a>
  <a href="https://wa.me/{WA}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg>WhatsApp</a>
  <a class="mbar-book" href="{BOOK}" target="_blank" rel="noopener">{ring_svg("mbar-ring")}{L('Book free', '免费预约', '免費預約')}</a>
</nav>
'''


def footer(slug):
    home = rel("", LANG)
    links = "".join(f'<li><a href="{rel(h, LANG)}">{L(*t)}</a></li>' for h, t in PAGES)
    return f'''<footer class="foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <a class="brand brand-foot" href="{home}" aria-label="{L('One Immigration Solutions, home', '英企国际 主页')}">{brand()}</a>
      <p>{L('Regulated by the Immigration Advice Authority (IAA). Registration number', '受英国移民咨询管理局（IAA）监管，注册编号', '受英國移民諮詢管理局（IAA）監管，註冊編號')} <span class="num">{IAA}</span></p>
    </div>
    <div>
      <h2 class="foot-h">{L('Office', '办公室', '辦公室')}</h2>
      <p>{ADDR}</p>
      <p>{L('Monday to Friday, 10:00 to 18:00', '周一至周五 10:00–18:00', '星期一至五 10:00–18:00')}</p>
    </div>
    <div>
      <h2 class="foot-h">{L('Contact', '联系', '聯絡')}</h2>
      <p><a href="tel:{TEL}">{PHONE}</a></p>
      <p><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {WA_SHOW}</a></p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div>
      <h2 class="foot-h">{L('Pages', '页面', '頁面')}</h2>
      <ul class="foot-links">{links}<li><a href="{rel("privacy.html", LANG)}">{L('Privacy', '隐私声明', '私隱聲明')}</a></li></ul>
      {lang_links(slug, "langs foot-langs")}
    </div>
  </div>
  <div class="wrap foot-end">
    <p>© 2026 One Immigration Solutions. {L('Photos: see credits on the privacy page.', '图片来源见隐私声明页。', '圖片來源見私隱聲明頁。')}</p>
    {concept_note()}
  </div>
</footer>
{mobile_bar()}
</body>
</html>
'''


def map_data():
    data = {
        "home": HOME,
        "mark": PFX + "assets/img/mark.svg",
        "label": L("No. 60 St Enoch Square", "60 号办公室", "60 號辦公室"),
        "min": L("min", "分钟", "分鐘"),
        "routes": [{"id": r["id"], "name": L(r["en"], r["zh"], T(r["zh"])), "min": r["min"], "start": r["start"], "coords": r["coords"]} for r in ROUTES],
    }
    return '<script type="application/json" id="map-data">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"


def route_min(i):
    return next(r for r in ROUTES if r["id"] == i)["min"]


def img(name, alt, w, h, cls="", lazy=True, sizes=None):
    la = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{PFX}assets/img/{name}.webp" width="{w}" height="{h}" alt="{alt}"{la}>'


def btn_book(label=None, cls="btn"):
    return f'<a class="{cls}" href="{BOOK}" target="_blank" rel="noopener">{label or L("Book a free consultation", "预约免费咨询", "預約免費諮詢")}</a>'


def btn_wa(cls="btn btn-line"):
    return f'<a class="{cls}" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp{"" if LANG != "en" else " " + WA_SHOW}</a>'


# ------------------------------------------------------------------ home
def page_index():
    slug = "index.html"
    out = head(slug, L("One Immigration Solutions: UK immigration advice on St Enoch Square, Glasgow",
                       "英企国际 One Immigration Solutions：格拉斯哥英国移民咨询",
                       "英企國際 One Immigration Solutions：格拉斯哥英國移民諮詢"),
               L("IAA-regulated immigration advice in Glasgow for family visas, Hong Kong BN(O), settlement and citizenship. Free first consultation.",
                 "格拉斯哥 IAA 持牌移民顾问：配偶及家庭签证、BN(O)、永居、入籍。首次咨询免费。",
                 "格拉斯哥 IAA 持牌移民顧問：配偶及家庭簽證、BN(O)、永居、入籍。首次諮詢免費。"))
    out += header(slug)
    sub, arg, cen = route_min("subway"), route_min("argyle"), route_min("central")
    out += f'''<main id="main">
<section class="hero" aria-labelledby="h1">
  <div class="hero-map" data-map="hero">
    {img("map-static", "", 1600, 800, "map-static", lazy=False)}
  </div>
  <div class="wrap hero-wrap">
    <div class="hero-panel">
      <h1 id="h1">{L("One adviser, from first visa to British passport", "由签证到入籍，同一位顾问陪你走完", "由簽證到入籍，同一位顧問陪你行完")}</h1>
      <p class="lede">{L("Jacqueline's team on St Enoch Square speaks English, Mandarin, Cantonese and Malay. First consultation free.",
                          "Jacqueline 的团队讲普通话、粤语、英语、马来语。首次咨询免费。",
                          "Jacqueline 的團隊講廣東話、普通話、英語、馬來語。首次諮詢免費。")}</p>
      <div class="actions">{btn_book()}{btn_wa()}</div>
      <p class="proof">{ring_svg("proof-ring")}<span>{L("IAA regulated", "IAA 持牌", "IAA 持牌")} <span class="num">{IAA}</span> · <a href="tel:{TEL}">{PHONE}</a></span></p>
    </div>
  </div>
  <p class="map-key wrap" aria-hidden="true"><span>{L("Walking times", "步行时间", "步行時間")}</span></p>
  {map_data()}
</section>

<figure class="band">
  {img("st-enoch-subway-dusk", L("The red sandstone St Enoch subway building in St Enoch Square, Glasgow, at dusk", "黄昏时的格拉斯哥 St Enoch Square 红砂岩地铁站旧楼"), 1024, 577)}
  <figcaption class="wrap">{L(f"St Enoch Square. We are at No. 60, opposite the St Enoch Centre, {sub} minute from the Subway.",
                                 f"St Enoch Square。我们在 60 号，St Enoch 购物中心对面，离地铁站步行 {sub} 分钟。",
                                 f"St Enoch Square。我們在 60 號，St Enoch 購物中心對面，離地鐵站步行 {sub} 分鐘。")}</figcaption>
</figure>

<section class="sec services" aria-labelledby="h-serv">
  <div class="wrap">
    <h2 id="h-serv">{L("What are you applying for?", "你要申请哪一种签证？", "你要申請哪一種簽證？")}</h2>
    <div class="cards">
      {card("family", "rings", L("Wedding rings on two hands", "两只戴着婚戒的手", "兩隻戴着婚戒的手"),
            L("Spouse &amp; family visas", "配偶及家庭签证", "配偶及家庭簽證"),
            L("Partners, children and parents. First applications since 11 April 2024 need £29,000 income or savings instead.",
              "配偶、子女、父母团聚。2024 年 4 月 11 日起首次申请，收入门槛为 £29,000，或以存款代替。",
              "配偶、子女、父母團聚。2024 年 4 月 11 日起首次申請，入息門檻為 £29,000，或以存款代替。"))}
      {card("bno", "hong-kong", L("Victoria Harbour and the Hong Kong skyline", "香港维多利亚港", "香港維多利亞港"),
            L("Hong Kong BN(O)", "香港 BN(O) 签证", "香港 BN(O) 簽證"),
            L("First visa, extension, family members, then settlement and citizenship.",
              "首次申请、续签、家属申请，再到永居及入籍。",
              "首次申請、續簽、家屬申請，再到永居及入籍。"))}
      {card("ilr", "glasgow-merchant-city", L("Rooftops of Glasgow's Merchant City", "格拉斯哥 Merchant City 一带的屋顶", "格拉斯哥 Merchant City 一帶的屋頂"),
            L("Settlement (ILR)", "永久居留（ILR）", "永久居留（ILR）"),
            L("Settlement rules are being reformed. Check your qualifying date with us before you apply.",
              "永居规则正在改革，申请前先跟我们核对你的合资格日期。",
              "永居規則正在改革，申請前先跟我們核對你的合資格日期。"))}
      {card("citizenship", "clyde-glasgow-bridge", L("The River Clyde seen from Glasgow Bridge, beside St Enoch", "从 Glasgow Bridge 望向克莱德河", "從 Glasgow Bridge 望向克萊德河"),
            L("British citizenship", "入籍英国", "入籍英國"),
            L("Naturalisation for adults, registration for children, and the British passport after.",
              "成人入籍、子女登记入籍，以及之后的英国护照申请。",
              "成人入籍、子女登記入籍，以及之後的英國護照申請。"))}
    </div>
    <p class="more-routes">{L("Also:", "其他：")} {", ".join(L(*x) for x in [
        ("eVisa &amp; UKVI accounts", "eVisa 及 UKVI 账户", "eVisa 及 UKVI 帳戶"), ("further leave", "续签", "續簽"),
        ("visitor visas", "旅游探亲签证", "旅遊探親簽證"), ("Graduate route", "毕业生签证", "畢業生簽證"),
        ("Skilled Worker", "技术工人签证", "技術工人簽證"), ("EU Settlement Scheme", "欧盟定居计划", "歐盟定居計劃")])}.
      <a href="{rel("services.html", LANG)}">{L("All visas we handle", "查看全部签证服务", "查看全部簽證服務")}</a></p>
  </div>
</section>

<section class="sec check" aria-labelledby="h-check">
  <div class="wrap check-grid">
    <div>
      <h2 id="h-check">{L("Applying yourself? Have it checked first", "自己申请？递交前先让我们检查", "自己申請？遞交前先讓我們檢查")}</h2>
      <p>{L("A bank statement one day out of date is enough for a refusal, and the Home Office keeps the fee. For a small charge we go through your form and documents with you.",
            "银行月结单过期一天，就足以被拒签，申请费也不退。我们收取少量费用，和你逐页检查表格及文件。",
            "銀行月結單過期一天，已足以被拒簽，申請費亦不退還。我們收取少量費用，和你逐頁檢查表格及文件。")}</p>
      <a class="btn btn-line" href="{rel("services.html", LANG)}#check">{L("How the check works", "检查服务详情", "檢查服務詳情")}</a>
    </div>
    <ul class="checklist" aria-label="{L('What we confirm', '我们确认的三件事', '我們確認的三件事')}">
      <li>{ring_svg("tick-ring")}<span><b>{L("Valid", "有效")}</b>{L("the right form, fee and visa type", "表格、费用、签证类别正确", "表格、費用、簽證類別正確")}</span></li>
      <li>{ring_svg("tick-ring")}<span><b>{L("Complete", "齐全", "齊全")}</b>{L("every document, in date", "文件齐全，全部在有效期内", "文件齊全，全部在有效期內")}</span></li>
      <li>{ring_svg("tick-ring")}<span><b>{L("Meets the rules", "符合规定", "符合規定")}</b>{L("for the visa you are applying for", "符合你所申请签证的要求", "符合你所申請簽證的要求")}</span></li>
    </ul>
  </div>
</section>

<section class="sec loop-sec" aria-labelledby="h-loop">
  <div class="wrap loop-grid">
    <figure class="loop-photo">{img("subway-train", L("An orange Glasgow Subway train at a platform", "停在月台的格拉斯哥橙色地铁列车", "停在月台的格拉斯哥橙色地鐵列車"), 1024, 768)}</figure>
    <div>
      <h2 id="h-loop">{L("How a case runs", "一宗案件怎样进行", "一宗個案怎樣進行")}</h2>
      <ol class="loop">
        <li><b>{L("Free consultation", "免费咨询", "免費諮詢")}</b><span>{L("In person on St Enoch Square, three a week. Book ahead.", "在 St Enoch Square 面谈，每周三个名额，须预约。", "在 St Enoch Square 面談，每星期三個名額，須預約。")}</span></li>
        <li><b>{L("Fixed fee", "固定收费", "固定收費")}</b><span>{L("You know the cost before we start.", "开始前你已知道全部费用。", "開始前你已知道全部費用。")}</span></li>
        <li><b>{L("Documents", "整理文件", "整理文件")}</b><span>{L("We prepare and check every page with you.", "我们和你一起准备及检查每一页。", "我們和你一起準備及檢查每一頁。")}</span></li>
        <li><b>{L("Submission", "递交申请", "遞交申請")}</b><span>{L("Some cases are decided the same day through the Home Office premium service.", "部分个案可经内政部优先服务即日获批。", "部分個案可經內政部優先服務即日獲批。")}</span></li>
      </ol>
    </div>
  </div>
</section>

<section class="sec langs-sec" aria-labelledby="h-lang">
  <div class="wrap langs-grid">
    <div>
      <h2 id="h-lang">{L("Four languages at one desk", "一张桌子，四种语言", "一張枱，四種語言")}</h2>
      <ul class="tongues">
        <li lang="en">English</li><li lang="zh-Hans">普通话</li><li lang="zh-Hant-HK">廣東話</li><li lang="ms">Bahasa Melayu</li>
      </ul>
      <p>{L("For any other language we book an impartial translator.", "其他语言，我们会安排中立的翻译员。", "其他語言，我們會安排中立的翻譯員。")}</p>
    </div>
    <figure>{img("passport-stamps", L("Passport pages stamped in Malaysia, Macau and Hong Kong", "盖有马来西亚、澳门、香港出入境印章的护照内页", "蓋有馬來西亞、澳門、香港出入境印章的護照內頁"), 1024, 768)}
      <figcaption>{L("Malaysia, Macau, Hong Kong: where many of our clients started", "马来西亚、澳门、香港：不少客人从这里出发", "馬來西亞、澳門、香港：不少客人由這裏出發")}</figcaption></figure>
  </div>
</section>

<section class="sec quotes-sec" aria-labelledby="h-q">
  <div class="wrap">
    <h2 id="h-q">{L("What clients wrote", "客人怎么说", "客人怎樣說")}</h2>
    <div class="quotes">
      {quote("We found Jacqueline at One Immigration Solutions to be above all else HONEST!", "Y He", L("Spouse visa extension, 2020", "配偶签证续签，2020", "配偶簽證續簽，2020"))}
      {quote("Usually spouse visa need to wait eight weeks to get the result, but with the help of Jacqueline, I got a visa in about five weeks.", "Q Yan", L("Spouse visa, 2019", "配偶签证，2019", "配偶簽證，2019"))}
      {quote("Her replies to us were always timely and detailed.", "Winston Wong", L("Settlement for a child, 2020", "子女定居签证，2020", "子女定居簽證，2020"))}
    </div>
    <p class="quotes-more">{'' if LANG == 'en' else L('', '评语原文为英文。', '評語原文為英文。') + ' '}<a href="{rel("about.html", LANG)}#reviews">{L("Read all reviews", "查看全部评语", "查看全部評語")}</a></p>
  </div>
</section>

<section class="sec visit" aria-labelledby="h-visit">
  <div class="wrap visit-grid">
    <figure>{img("st-enoch-station-rain", L("The St Enoch subway building on a wet afternoon, with the St Enoch Centre behind", "雨中的 St Enoch 地铁站旧楼，后面是 St Enoch 购物中心", "雨中的 St Enoch 地鐵站舊樓，後面是 St Enoch 購物中心"), 1024, 768)}</figure>
    <div>
      <h2 id="h-visit">{L("Come to No. 60", "到 60 号来找我们", "到 60 號來找我們")}</h2>
      <p class="addr">{ADDR}</p>
      <ul class="walks">
        <li><span class="num">{sub}′</span> {L("St Enoch Subway", "St Enoch 地铁站", "St Enoch 地鐵站")}</li>
        <li><span class="num">{arg}′</span> {L("Argyle Street station", "Argyle Street 火车站", "Argyle Street 火車站")}</li>
        <li><span class="num">{cen}′</span> {L("Glasgow Central", "格拉斯哥中央车站", "格拉斯哥中央車站")}</li>
      </ul>
      <p>{L("Monday to Friday, 10:00 to 18:00. Parking inside the St Enoch Centre.", "周一至周五 10:00–18:00。St Enoch 购物中心内有停车场。", "星期一至五 10:00–18:00。St Enoch 購物中心內有停車場。")}</p>
      <div class="actions">{btn_book()}<a class="btn btn-line" href="{rel("contact.html", LANG)}">{L("Map and contact", "地图及联系方式", "地圖及聯絡方法")}</a></div>
    </div>
  </div>
</section>
</main>
'''
    out += footer(slug)
    return out


def card(anchor, image, alt, title, text):
    return f'''<a class="card" href="{rel("services.html", LANG)}#{anchor}">
        {img(image, alt, 800, 600)}
        <span class="card-body"><span class="card-h">{title}</span><span class="card-t">{text}</span></span>
      </a>'''


def quote(text, who, what):
    return f'''<figure class="quote">{ring_svg("q-ring")}
        <blockquote lang="en"><p>{text}</p></blockquote>
        <figcaption><b>{who}</b> {what}</figcaption>
      </figure>'''


# ------------------------------------------------------------------ services
def page_services():
    slug = "services.html"
    out = head(slug, L("Visas we handle · One Immigration Solutions", "签证服务 · 英企国际", "簽證服務 · 英企國際"),
               L("Spouse and family visas, Hong Kong BN(O), ILR, British citizenship, eVisa and other UK visas, from an IAA-regulated adviser in Glasgow.",
                 "配偶及家庭签证、BN(O)、永居、入籍、eVisa 及其他英国签证。", "配偶及家庭簽證、BN(O)、永居、入籍、eVisa 及其他英國簽證。"))
    out += header(slug)
    out += f'''<main id="main">
<section class="page-head">
  <div class="wrap page-head-in">
    <div>
      <h1>{L("Visas we handle", "我们处理的签证", "我們處理的簽證")}</h1>
      <p class="lede">{L("Fixed fees, agreed before we start. The first consultation is free.", "固定收费，开始前先确认。首次咨询免费。", "固定收費，開始前先確認。首次諮詢免費。")}</p>
    </div>
    {ring_svg("page-ring")}
  </div>
  <nav class="toc wrap" aria-label="{L('On this page', '本页内容', '本頁內容')}">
    {"".join(f'<a href="#{a}">{L(*t)}</a>' for a, t in [
        ("family", ("Family", "家庭", "家庭")), ("bno", ("BN(O)", "BN(O)", "BN(O)")), ("ilr", ("Settlement", "永居", "永居")),
        ("citizenship", ("Citizenship", "入籍", "入籍")), ("evisa", ("eVisa", "eVisa", "eVisa")),
        ("other", ("Other visas", "其他签证", "其他簽證")), ("check", ("Checking service", "检查服务", "檢查服務"))])}
  </nav>
</section>
'''
    out += svc("family", "rings", L("Wedding rings on two hands", "两只戴着婚戒的手", "兩隻戴着婚戒的手"),
               L("Spouse, partner &amp; family visas", "配偶、伴侣及家庭签证", "配偶、伴侶及家庭簽證"),
               L("To live with a partner, parent or child who is British, settled, a refugee, or has status under the EU Settlement Scheme.",
                 "与身为英国公民、已定居、难民，或持欧盟定居身份的配偶、父母或子女在英国一起生活。",
                 "與身為英國公民、已定居、難民，或持歐盟定居身份的配偶、父母或子女在英國一起生活。"),
               [L("Spouse, civil partner, unmarried partner and fiancé(e) visas, and marriage visitor visas", "配偶、民事伴侣、未婚伴侣及未婚夫妻签证，以及赴英结婚签证", "配偶、民事伴侶、未婚伴侶及未婚夫妻簽證，以及赴英結婚簽證"),
                L("Parents of a child in the UK, children joining a parent, adult dependent relatives", "在英子女的父母、子女来英团聚、成年受养亲属", "在英子女的父母、子女來英團聚、成年受養親屬"),
                L("First applications since 11 April 2024: £29,000 income, or £88,500 savings. Earlier applications keep £18,600", "2024 年 4 月 11 日起的首次申请：收入 £29,000，或存款 £88,500；之前的申请沿用 £18,600", "2024 年 4 月 11 日起的首次申請：入息 £29,000，或存款 £88,500；之前的申請沿用 £18,600"),
                L("Extensions after 30 months, then settlement", "30 个月后续签，之后申请永居", "30 個月後續簽，之後申請永居")])
    out += svc("bno", "hong-kong", L("Victoria Harbour and the Hong Kong skyline", "香港维多利亚港", "香港維多利亞港"),
               L("Hong Kong BN(O) visa", "香港 BN(O) 签证", "香港 BN(O) 簽證"),
               L("For BN(O) status holders and their close family. You don't need a valid BN(O) passport to apply.",
                 "适用于 BN(O) 身份持有人及其近亲。申请时不需要有效的 BN(O) 护照。",
                 "適用於 BN(O) 身份持有人及其近親。申請時不需要有效的 BN(O) 護照。"),
               [L("Spouse or partner, children under 18, and adult children born on or after 1 July 1997 with their own families", "配偶或伴侣、18 岁以下子女，以及 1997 年 7 月 1 日或之后出生的成年子女及其家人", "配偶或伴侶、18 歲以下子女，以及 1997 年 7 月 1 日或之後出生的成年子女及其家人"),
                L("Accommodation and money for 6 months, and a TB test if applying from Hong Kong", "须有 6 个月的住宿及生活费，在香港申请须做肺结核检查", "須有 6 個月的住宿及生活費，在香港申請須做肺結核檢查"),
                L("Extensions, family members joining later, then ILR and citizenship", "续签、家人其后来英，再到永居及入籍", "續簽、家人其後來英，再到永居及入籍"),
                L("Children of BN(O) families can sometimes register as British sooner", "BN(O) 家庭的子女，有时可以更早登记入籍", "BN(O) 家庭的子女，有時可以更早登記入籍")])
    out += svc("ilr", "glasgow-merchant-city", L("Rooftops of Glasgow's Merchant City", "格拉斯哥 Merchant City 一带的屋顶", "格拉斯哥 Merchant City 一帶的屋頂"),
               L("Settlement: indefinite leave to remain", "永久居留（ILR）", "永久居留（ILR）"),
               L("ILR lets you live, work and study in the UK without a time limit, and is the step before citizenship.",
                 "永居让你在英国生活、工作、读书不受时间限制，也是入籍前的一步。",
                 "永居讓你在英國生活、工作、讀書不受時間限制，亦是入籍前的一步。"),
               [L("Family, Skilled Worker, BN(O), Innovator and long residence routes", "家庭、技术工人、BN(O)、创新者及长期居留等途径", "家庭、技術工人、BN(O)、創新者及長期居留等途徑"),
                L("Life in the UK test, English at B1, and limits on time spent abroad", "英国生活测试、B1 英语，以及离境日数限制", "英國生活測試、B1 英語，以及離境日數限制"),
                L("The Home Office is reforming settlement. Qualifying periods may change, so check your date before counting on it", "内政部正在改革永居制度，合资格年期可能改变，先核对你的日期", "內政部正在改革永居制度，合資格年期可能改變，先核對你的日期")])
    out += svc("citizenship", "clyde-glasgow-bridge", L("The River Clyde seen from Glasgow Bridge, beside St Enoch", "从 Glasgow Bridge 望向克莱德河", "從 Glasgow Bridge 望向克萊德河"),
               L("British citizenship and passports", "入籍英国及英国护照", "入籍英國及英國護照"),
               L("Naturalisation for adults and registration for children, then the first British passport.",
                 "成人入籍、子女登记入籍，然后申请第一本英国护照。", "成人入籍、子女登記入籍，然後申請第一本英國護照。"),
               [L("Usually 5 years in the UK and ILR held for 12 months; spouses of British citizens can apply once they have ILR", "一般须在英 5 年并持永居满 12 个月；英国公民的配偶取得永居后即可申请", "一般須在英 5 年並持永居滿 12 個月；英國公民的配偶取得永居後即可申請"),
                L("No more than 450 days abroad in 5 years, and 90 in the last year", "5 年内离境不超过 450 天，最后一年不超过 90 天", "5 年內離境不超過 450 天，最後一年不超過 90 天"),
                L("Registering children, including children of BN(O) families", "子女登记入籍，包括 BN(O) 家庭的子女", "子女登記入籍，包括 BN(O) 家庭的子女"),
                L("First passports, renewals and lost passports", "首次申请护照、换领及遗失补领", "首次申請護照、換領及遺失補領")])
    out += svc("evisa", "subway-roundel", L("The orange Glasgow Subway roundel on a platform wall", "月台墙上的格拉斯哥地铁橙色圆形标志", "月台牆上的格拉斯哥地鐵橙色圓形標誌"),
               L("eVisa and UKVI account help", "eVisa 及 UKVI 账户协助", "eVisa 及 UKVI 帳戶協助"),
               L("Your immigration status is now digital. If your UKVI account is wrong, proving your right to work or rent gets hard.",
                 "移民身份已全面电子化。UKVI 账户出错，证明工作或租屋权利就会很麻烦。",
                 "移民身份已全面電子化。UKVI 帳戶出錯，證明工作或租屋權利就會很麻煩。"),
               [L("Setting up a UKVI account and linking your eVisa", "开设 UKVI 账户并连结 eVisa", "開設 UKVI 帳戶並連結 eVisa"),
                L("Adding a new passport, correcting details, getting a share code", "加入新护照、修正资料、取得分享码", "加入新護照、修正資料、取得分享碼"),
                L("Help for people who used to rely on a BRP or a stamp in an old passport", "曾经依靠 BRP 或旧护照印章证明身份的人士", "曾經依靠 BRP 或舊護照印章證明身份的人士")])
    out += f'''<section class="sec svc svc-other" id="other" aria-labelledby="h-other">
  <div class="wrap">
    <h2 id="h-other">{L("Other visas", "其他签证", "其他簽證")}</h2>
    <dl class="other">
      {other(L("Further leave to remain", "续签", "續簽"), L("Extending or switching your visa from inside the UK.", "在英国境内续签或转换签证类别。", "在英國境內續簽或轉換簽證類別。"))}
      {other(L("Visitor visas", "旅游探亲签证", "旅遊探親簽證"), L("Family visits, tourism and business trips of up to six months.", "探亲、旅游、商务访问，最长六个月。", "探親、旅遊、商務訪問，最長六個月。"))}
      {other(L("Graduate route", "毕业生签证", "畢業生簽證"), L("Two years after a UK degree, three after a PhD. Applications from 1 January 2027 get 18 months.", "英国学位毕业后两年，博士三年。2027 年 1 月 1 日起申请改为 18 个月。", "英國學位畢業後兩年，博士三年。2027 年 1 月 1 日起申請改為 18 個月。"))}
      {other(L("Skilled Worker", "技术工人签证", "技術工人簽證"), L("For workers with a job offer from a licensed sponsor, and their families.", "持有持牌担保雇主聘书的工人及其家属。", "持有持牌擔保僱主聘書的工人及其家屬。"))}
      {other(L("Innovator Founder", "创新创始人签证", "創新創辦人簽證"), L("For people starting an innovative business in the UK.", "在英国创办创新企业的人士。", "在英國創辦創新企業的人士。"))}
      {other(L("EU Settlement Scheme", "欧盟定居计划", "歐盟定居計劃"), L("Pre-settled to settled status, and family members joining.", "由预定居转为定居身份，以及家人来英团聚。", "由預定居轉為定居身份，以及家人來英團聚。"))}
      {other(L("Children under 18", "18 岁以下子女", "18 歲以下子女"), L("Children joining parents who live in the UK.", "子女来英与在英国居住的父母团聚。", "子女來英與在英國居住的父母團聚。"))}
      {other(L("Employers and organisations", "雇主及机构", "僱主及機構"), L("Businesses, colleges and charities sponsoring staff or students.", "担保员工或学生的企业、学院及慈善机构。", "擔保員工或學生的企業、學院及慈善機構。"))}
    </dl>
  </div>
</section>

<section class="sec check" id="check" aria-labelledby="h-check">
  <div class="wrap check-grid">
    <div>
      <h2 id="h-check">{L("Visa application checking service", "签证申请检查服务", "簽證申請檢查服務")}</h2>
      <p>{L("For people preparing their own application. We have seen refusals for bank statements one day out of date, the wrong visa type, and forms filled in wrongly. The Home Office keeps the fee.",
            "适合自己准备申请的人。我们见过因银行月结单过期一天、申请错签证类别、表格填错而被拒签的个案，申请费不会退还。",
            "適合自己準備申請的人。我們見過因銀行月結單過期一天、申請錯簽證類別、表格填錯而被拒簽的個案，申請費不會退還。")}</p>
      <p>{L("For a small charge we check everything with you before you submit, and tell you what to change.", "我们收取少量费用，在你递交前一起检查，并告诉你需要修改甚么。", "我們收取少量費用，在你遞交前一起檢查，並告訴你需要修改甚麼。")}</p>
      <div class="actions">{btn_book(L("Book a check", "预约检查", "預約檢查"))}</div>
    </div>
    <ul class="checklist" aria-label="{L('What we confirm', '我们确认的三件事', '我們確認的三件事')}">
      <li>{ring_svg("tick-ring")}<span><b>{L("Valid", "有效")}</b>{L("the right form, fee and visa type", "表格、费用、签证类别正确", "表格、費用、簽證類別正確")}</span></li>
      <li>{ring_svg("tick-ring")}<span><b>{L("Complete", "齐全", "齊全")}</b>{L("every document, in date", "文件齐全，全部在有效期内", "文件齊全，全部在有效期內")}</span></li>
      <li>{ring_svg("tick-ring")}<span><b>{L("Meets the rules", "符合规定", "符合規定")}</b>{L("for the visa you are applying for", "符合你所申请签证的要求", "符合你所申請簽證的要求")}</span></li>
    </ul>
  </div>
</section>
<p class="wrap note">{L("Figures on this page are a summary, not advice. Rules change often; we confirm the current rules for your case at the consultation.",
                        "本页数字只属概要，并非法律意见。规则经常改变，我们会在咨询时按你的情况确认最新规定。",
                        "本頁數字只屬概要，並非法律意見。規則經常改變，我們會在諮詢時按你的情況確認最新規定。")}</p>
</main>
'''
    out += footer(slug)
    return out


def svc(anchor, image, alt, title, intro, points):
    lis = "".join(f"<li>{p}</li>" for p in points)
    return f'''<section class="sec svc" id="{anchor}" aria-labelledby="h-{anchor}">
  <div class="wrap svc-grid">
    <figure>{img(image, alt, 1024, 700)}</figure>
    <div>
      <h2 id="h-{anchor}">{title}</h2>
      <p class="svc-intro">{intro}</p>
      <ul class="points">{lis}</ul>
      <a class="text-link" href="{BOOK}" target="_blank" rel="noopener">{L("Ask at a free consultation", "免费咨询时问我们", "免費諮詢時問我們")}</a>
    </div>
  </div>
</section>
'''


def other(t, d):
    return f"<div><dt>{t}</dt><dd>{d}</dd></div>"


# ------------------------------------------------------------------ about
REVIEWS = [
    ("Y He", ("Spouse visa extension, July 2020", "配偶签证续签，2020 年 7 月", "配偶簽證續簽，2020 年 7 月"),
     "Jacqueline applied successfully for our first spouse visa 30 months previous 2017, and again this time round in July 2020 another 30 months without problems. In all honesty we have been to other people before, (claiming to be Lawyers in this field) We found Jacqueline at One immigration solution’s to be above all else HONEST!"),
    ("B Garbuja", ("Skilled worker with dependant, July 2022", "技术工人及家属，2022 年 7 月", "技術工人及家屬，2022 年 7 月"),
     "Jacqueline is one of the best and professional advisor I have ever met. She was very friendly and a good advisor. I would like to recommend Jacqueline to everyone."),
    ("Winston Wong", ("Settlement for a child, January 2020", "子女定居签证，2020 年 1 月", "子女定居簽證，2020 年 1 月"),
     "Her replies to us were always timely and detailed. She and her team have given us lots of valuable advices and assistance on preparing the supporting documents for the application. Our application has been much faster than our expectation."),
    ("Q Yan", ("Spouse visa, August 2019", "配偶签证，2019 年 8 月", "配偶簽證，2019 年 8 月"),
     "Usually spouse visa need to wait eight weeks to get the result, but with the help of Jacqueline, I got a visa in about five weeks. She also help me to book for English exam and sort out payment with Home Office."),
    ("M Wong", ("Overseas business representative, October 2020", "海外企业代表签证，2020 年 10 月", "海外企業代表簽證，2020 年 10 月"),
     "Jacquline has a lot of patience handling with my difficult case. She is the most organised person I have ever seen."),
    ("R Tang", ("Innovator visa, June 2020", "创新者签证，2020 年 6 月", "創新者簽證，2020 年 6 月"),
     "My family and I are extremely grateful to Jacqueline and her teammates. They were very efficient and highly professional. Proper guidance and assistance throughout the entire immigration process."),
    ("J Ping", ("EEA pre-settled status, December 2020", "欧盟预定居身份，2020 年 12 月", "歐盟預定居身份，2020 年 12 月"),
     "Jacqueline is really helpful and she makes everything clear with me. She explained the complicated process with precise and professional words."),
    ("M Cheung", ("Spouse visa, October 2020", "配偶签证，2020 年 10 月", "配偶簽證，2020 年 10 月"),
     "One Immigration Solutions helps me to go through the whole visa application process very smoothly and quickly. Jacqueline and her team are able to answer all my question promptly."),
]


def page_about():
    slug = "about.html"
    out = head(slug, L("About and reviews · One Immigration Solutions", "关于我们 · 英企国际", "關於我們 · 英企國際"),
               L("A Glasgow immigration practice on St Enoch Square: who we help, how we work, and what clients say.",
                 "位于格拉斯哥 St Enoch Square 的移民咨询公司：服务对象、工作方式及客人评语。",
                 "位於格拉斯哥 St Enoch Square 的移民諮詢公司：服務對象、工作方式及客人評語。"))
    out += header(slug)
    revs = "".join(f'''<figure class="review">
        <blockquote lang="en"><p>{t}</p></blockquote>
        <figcaption><b>{n}</b> {L(*w)}</figcaption>
      </figure>''' for n, w, t in REVIEWS)
    out += f'''<main id="main">
<section class="page-head">
  <div class="wrap page-head-in">
    <div>
      <h1>{L("Plain advice, one adviser, a fixed fee", "说话直接，一位顾问，固定收费", "說話直接，一位顧問，固定收費")}</h1>
      <p class="lede">{L("We advise families, students, workers, employers, colleges and charities from our office on St Enoch Square.",
                         "我们在 St Enoch Square 的办公室，为家庭、学生、工人、雇主、学院及慈善机构提供移民咨询。",
                         "我們在 St Enoch Square 的辦公室，為家庭、學生、工人、僱主、學院及慈善機構提供移民諮詢。")}</p>
    </div>
    {ring_svg("page-ring")}
  </div>
</section>
<figure class="band band-short">
  {img("glasgow-merchant-city", L("Rooftops of Glasgow's Merchant City", "格拉斯哥 Merchant City 一带的屋顶", "格拉斯哥 Merchant City 一帶的屋頂"), 1024, 683)}
</figure>
<section class="sec" aria-labelledby="h-how">
  <div class="wrap">
    <h2 id="h-how">{L("How we work", "我们的做法", "我們的做法")}</h2>
    <div class="fours">
      <div>{ring_svg("four-ring")}<h3>{L("Direct access to your adviser", "直接联系你的顾问", "直接聯絡你的顧問")}</h3><p>{L("The person who takes your case answers your questions.", "接手你个案的人，就是回答你问题的人。", "接手你個案的人，就是回答你問題的人。")}</p></div>
      <div>{ring_svg("four-ring")}<h3>{L("Fixed fees", "固定收费", "固定收費")}</h3><p>{L("Agreed before we start, so the cost doesn't creep up.", "开始前确认，费用不会越滚越多。", "開始前確認，費用不會愈滾愈多。")}</p></div>
      <div>{ring_svg("four-ring")}<h3>{L("Document checking", "文件检查", "文件檢查")}</h3><p>{L("If you apply yourself, we check it before you submit.", "如果你自己申请，我们在递交前替你检查。", "如果你自己申請，我們在遞交前替你檢查。")}</p></div>
      <div>{ring_svg("four-ring")}<h3>{L("Same-day decisions", "即日决定", "即日決定")}</h3><p>{L("Some applications can go through the Home Office premium service. The Home Office charges extra; our fee stays the same.", "部分申请可使用内政部优先服务。内政部另收费用，我们的收费不变。", "部分申請可使用內政部優先服務。內政部另收費用，我們的收費不變。")}</p></div>
    </div>
  </div>
</section>
<section class="sec team" aria-labelledby="h-team">
  <div class="wrap team-grid">
    <figure>{img("st-enoch-subway-dusk", L("St Enoch Square at dusk", "黄昏时的 St Enoch Square", "黃昏時的 St Enoch Square"), 1024, 577)}</figure>
    <div>
      <h2 id="h-team">{L("The team", "团队", "團隊")}</h2>
      <p>{L("Clients mostly meet Jacqueline, our immigration adviser. Behind her are case assistants who know the paperwork, and linguists who work in Mandarin, Cantonese and Malay.",
            "客人大多直接与移民顾问 Jacqueline 见面。她身后有熟悉文件的个案助理，以及会说普通话、粤语和马来语的语言专员。",
            "客人大多直接與移民顧問 Jacqueline 見面。她身後有熟悉文件的個案助理，以及會說廣東話、普通話和馬來語的語言專員。")}</p>
      <p>{L("We are regulated by the Immigration Advice Authority, registration number", "我们受英国移民咨询管理局（IAA）监管，注册编号", "我們受英國移民諮詢管理局（IAA）監管，註冊編號")} <span class="num">{IAA}</span>.</p>
    </div>
  </div>
</section>
<section class="sec reviews" id="reviews" aria-labelledby="h-rev">
  <div class="wrap">
    <h2 id="h-rev">{L("Reviews", "客人评语", "客人評語")}</h2>
    <p class="sec-intro">{L("Shared with the clients' permission, in their own words.", "经客人同意后刊登，保留原文（英文）。", "經客人同意後刊登，保留原文（英文）。")}</p>
    <div class="review-grid">{revs}</div>
  </div>
</section>
</main>
'''
    out += footer(slug)
    return out


# ------------------------------------------------------------------ contact
def page_contact():
    slug = "contact.html"
    out = head(slug, L("Visit and book · One Immigration Solutions", "预约及到访 · 英企国际", "預約及到訪 · 英企國際"),
               L("Free consultations at 60 St Enoch Square, Glasgow. Book online, call, WhatsApp, WeChat or email.",
                 "格拉斯哥 60 St Enoch Square 免费咨询。网上预约、电话、WhatsApp、微信或电邮。",
                 "格拉斯哥 60 St Enoch Square 免費諮詢。網上預約、電話、WhatsApp、微信或電郵。"))
    out += header(slug)
    topics = [("Spouse or family visa", "配偶或家庭签证", "配偶或家庭簽證"), ("Hong Kong BN(O)", "香港 BN(O)", "香港 BN(O)"),
              ("Settlement (ILR)", "永久居留", "永久居留"), ("British citizenship", "入籍英国", "入籍英國"),
              ("eVisa or UKVI account", "eVisa 或 UKVI 账户", "eVisa 或 UKVI 帳戶"), ("Checking my own application", "检查自己的申请", "檢查自己的申請"),
              ("Work, study or business visa", "工作、留学或商业签证", "工作、留學或商業簽證"), ("Something else", "其他", "其他")]
    opts = "".join(f"<option>{L(*t)}</option>" for t in topics)
    out += f'''<main id="main">
<section class="page-head">
  <div class="wrap page-head-in">
    <div>
      <h1>{L("Book a free consultation", "预约免费咨询", "預約免費諮詢")}</h1>
      <p class="lede">{L("Three free consultations a week, in person at our office. Book ahead; we can't see walk-ins.",
                         "每周三个免费咨询名额，在办公室面谈。请先预约，恕不接待未预约的访客。",
                         "每星期三個免費諮詢名額，在辦公室面談。請先預約，恕不接待未預約的訪客。")}</p>
      <div class="actions">{btn_book(L("Choose a date and time", "选择日期及时间", "選擇日期及時間"))}{btn_wa()}</div>
    </div>
    {ring_svg("page-ring")}
  </div>
</section>
<section class="sec contact" aria-labelledby="h-where">
  <div class="wrap contact-grid">
    <div class="contact-map" data-map="contact">
      {img("map-static", L("Map of St Enoch Square with walking routes from the stations", "St Enoch Square 一带地图及由车站步行路线", "St Enoch Square 一帶地圖及由車站步行路線"), 1600, 800, "map-static")}
    </div>
    <div>
      <h2 id="h-where">{L("Where to find us", "怎样找到我们", "怎樣找到我們")}</h2>
      <p class="addr">{ADDR}</p>
      <p>{L("On the west side of the square, opposite the St Enoch Centre. Parking inside the St Enoch Centre.", "在广场西面，St Enoch 购物中心对面。购物中心内有停车场。", "在廣場西面，St Enoch 購物中心對面。購物中心內有停車場。")}</p>
      <ul class="walks">
        {"".join(f'<li><span class="num">{r["min"]}′</span> {L(r["en"], r["zh"], T(r["zh"]))}</li>' for r in ROUTES)}
      </ul>
      <p>what3words <a href="https://what3words.com/{W3W}" target="_blank" rel="noopener">///{W3W}</a> · <a href="{GMAPS}" target="_blank" rel="noopener">{L("Google Maps", "Google 地图", "Google 地圖")}</a></p>
      <dl class="hours">
        <div><dt>{L("Monday to Friday", "周一至周五", "星期一至五")}</dt><dd class="num">10:00–18:00</dd></div>
        <div><dt>{L("Saturday and Sunday", "周六及周日", "星期六及日")}</dt><dd>{L("Closed", "休息")}</dd></div>
      </dl>
    </div>
  </div>
</section>
<section class="sec reach" aria-labelledby="h-reach">
  <div class="wrap reach-grid">
    <div>
      <h2 id="h-reach">{L("Living outside the UK?", "身在英国境外？", "身在英國境外？")}</h2>
      <p>{L("Message us on WhatsApp or WeChat, or email. We reply Monday to Friday, 10:00 to 18:00 UK time.", "可用 WhatsApp、微信或电邮联系，我们在英国时间周一至周五 10:00–18:00 回复。", "可用 WhatsApp、微信或電郵聯絡，我們在英國時間星期一至五 10:00–18:00 回覆。")}</p>
      <dl class="channels">
        <div><dt>{L("Phone", "电话", "電話")}</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
        <div><dt>WhatsApp</dt><dd><a href="https://wa.me/{WA}" target="_blank" rel="noopener">{WA_SHOW}</a></dd></div>
        <div><dt>{L("WeChat", "微信")}</dt><dd>{L("Add", "添加", "加入")} <span class="num">{WA_SHOW}</span></dd></div>
        <div><dt>{L("Email", "电邮", "電郵")}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
      </dl>
      <figure class="reach-photo">{img("subway-roundel", L("The orange Glasgow Subway roundel", "格拉斯哥地铁橙色圆形标志", "格拉斯哥地鐵橙色圓形標誌"), 1024, 765)}</figure>
    </div>
    <form class="ask-form" novalidate
      data-wa="{WA}" data-email="{EMAIL}"
      data-subject="{L('Enquiry from the website', '网站查询', '網站查詢')}"
      data-intro="{L('Hello One Immigration Solutions, I would like to ask about:', '你好，英企国际，我想查询：', '你好，英企國際，我想查詢：')}"
      data-invalid="{L('Please fill in the fields marked with a ring.', '请填写有圆圈标记的栏目。', '請填寫有圓圈標記的欄目。')}"
      data-opening="{L('Opening your message…', '正在打开讯息…', '正在打開訊息…')}">
      <h2>{L("Send us your question", "留下你的问题", "留下你的問題")}</h2>
      <p class="form-tip">{L("Tell us your current status and nationality. It saves a round of questions.", "请写下你现时的身份及国籍，可以省去来回询问。", "請寫下你現時的身份及國籍，可以省去來回詢問。")}</p>
      <label><span>{L("Your name", "姓名")} <span class="req" aria-hidden="true">◯</span></span><input name="name" required autocomplete="name" data-label="{L('Name', '姓名')}"></label>
      <label><span>{L("I would like to discuss", "想查询的事项", "想查詢的事項")} <span class="req" aria-hidden="true">◯</span></span><select name="topic" required data-label="{L('Topic', '事项', '事項')}"><option value="">{L('Choose one', '请选择', '請選擇')}</option>{opts}</select></label>
      <label>{L("Nationality", "国籍", "國籍")}<input name="nationality" autocomplete="country-name" data-label="{L('Nationality', '国籍', '國籍')}"></label>
      <label>{L("Current immigration status", "现时的移民身份", "現時的移民身份")}<input name="status" data-label="{L('Current status', '现时身份', '現時身份')}" placeholder="{L('e.g. spouse visa until May 2027', '例如：配偶签证，到 2027 年 5 月', '例如：配偶簽證，到 2027 年 5 月')}"></label>
      <label>{L("Phone or WhatsApp", "电话或 WhatsApp", "電話或 WhatsApp")}<input name="phone" type="tel" autocomplete="tel" data-label="{L('Phone', '电话', '電話')}"></label>
      <label><span>{L("Your question", "你的问题", "你的問題")} <span class="req" aria-hidden="true">◯</span></span><textarea name="message" rows="4" required data-label="{L('Question', '问题', '問題')}"></textarea></label>
      <div class="actions"><button class="btn" type="submit" value="wa">{L("Send by WhatsApp", "用 WhatsApp 发送", "用 WhatsApp 發送")}</button><button class="btn btn-line" type="submit" value="email">{L("Send by email", "用电邮发送", "用電郵發送")}</button></div>
      <p class="form-msg" role="status" aria-live="polite"></p>
      <p class="small">{L("Nothing is stored on this website: the button opens WhatsApp or your email app with your answers filled in.", "本网站不会储存任何资料：按钮会打开 WhatsApp 或电邮程序，并预先填好你的内容。", "本網站不會儲存任何資料：按鈕會打開 WhatsApp 或電郵程式，並預先填好你的內容。")}</p>
    </form>
  </div>
</section>
<p class="wrap note">{L("Free consultations help you check whether your plans are workable. Advice on your specific case starts once you become a client.",
                        "免费咨询帮你了解计划是否可行。针对个人情况的具体法律意见，须在正式委托后提供。",
                        "免費諮詢幫你了解計劃是否可行。針對個人情況的具體法律意見，須在正式委託後提供。")}</p>
{map_data()}
</main>
'''
    out += footer(slug)
    return out


# ------------------------------------------------------------------ privacy
CREDITS = [
    ("st-enoch-subway-dusk", "Former Glasgow Subway St. Enoch station building", "interbeat", "CC BY 2.0", "https://www.flickr.com/photos/interbeat/"),
    ("st-enoch-station-rain", "Glasgow St Enoch tube station", "Hugh Llewelyn", "CC BY-SA 2.0", "https://www.flickr.com/photos/camperdown/"),
    ("glasgow-merchant-city", "merchant city &amp; beyond", "_gee_", "CC BY 2.0", "https://www.flickr.com/"),
    ("subway-roundel", "Glasgow Subway modern design", "neate photos", "CC BY 2.0", "https://www.flickr.com/"),
    ("subway-train", "Glasgow Subway", "Reading Tom", "CC BY 2.0", "https://www.flickr.com/"),
    ("passport-stamps", "Malaysia, Macau, and Hong Kong passport stamps", "mroach", "CC BY-SA 2.0", "https://www.flickr.com/"),
    ("rings", "Rings", "Carlos Gracia", "CC BY 2.0", "https://www.flickr.com/"),
    ("clyde-glasgow-bridge", "Clyde River from the Glasgow Bridge", "string_bass_dave", "CC BY-SA 2.0", "https://www.flickr.com/"),
    ("hong-kong", "Hong Kong harbour (from oneimmigrationsolutions.com)", "Pixabay", "Pixabay licence", OFFICIAL),
]


def page_privacy():
    slug = "privacy.html"
    out = head(slug, L("Privacy · One Immigration Solutions", "隐私声明 · 英企国际", "私隱聲明 · 英企國際"),
               L("How One Immigration Solutions handles personal information.", "英企国际如何处理个人资料。", "英企國際如何處理個人資料。"))
    out += header(slug)
    creds = "".join(f'<li><b>{L("Photo", "图片", "圖片")}:</b> “{t}”, {a}, {lic}. <a href="{u}" target="_blank" rel="noopener">{L("Source", "来源", "來源")}</a></li>' for _, t, a, lic, u in CREDITS)
    out += f'''<main id="main">
<section class="page-head">
  <div class="wrap page-head-in"><div>
    <h1>{L("Privacy", "隐私声明", "私隱聲明")}</h1>
    <p class="lede">{L("Draft for One Immigration Solutions to review before use.", "草稿，须由英企国际审阅后才可使用。", "草稿，須由英企國際審閱後才可使用。")}</p>
  </div>{ring_svg("page-ring")}</div>
</section>
<section class="sec prose">
  <div class="wrap narrow">
    <h2>{L("What we collect", "我们收集的资料", "我們收集的資料")}</h2>
    <p>{L("Your name, contact details, nationality, immigration history and the documents you give us for your case. Immigration files often include sensitive information; we only ask for what the application needs.",
          "你的姓名、联系方式、国籍、移民记录，以及为申请而提供的文件。移民档案常含敏感资料，我们只索取申请所需的部分。",
          "你的姓名、聯絡方法、國籍、移民記錄，以及為申請而提供的文件。移民檔案常含敏感資料，我們只索取申請所需的部分。")}</p>
    <h2>{L("How we use it", "资料用途", "資料用途")}</h2>
    <p>{L("To answer your enquiry, give advice, and prepare and submit applications to the Home Office. We share information only with the Home Office and others your case needs, such as translators, or when the law requires it.",
          "用于回复查询、提供意见，以及准备和向内政部递交申请。我们只会与内政部及个案需要的人士（例如翻译员）分享资料，或在法律要求时提供。",
          "用於回覆查詢、提供意見，以及準備和向內政部遞交申請。我們只會與內政部及個案需要的人士（例如翻譯員）分享資料，或在法律要求時提供。")}</p>
    <h2>{L("This website", "本网站", "本網站")}</h2>
    <p>{L("This concept site sets no cookies and stores nothing you type. The enquiry form opens WhatsApp or your email app; from then on, those services' own privacy terms apply. The map loads tiles from OpenFreeMap.",
          "本概念网站不使用 cookies，也不储存你输入的内容。查询表格只会打开 WhatsApp 或电邮程序，之后适用该服务的私隐条款。地图图块来自 OpenFreeMap。",
          "本概念網站不使用 cookies，亦不儲存你輸入的內容。查詢表格只會打開 WhatsApp 或電郵程式，之後適用該服務的私隱條款。地圖圖塊來自 OpenFreeMap。")}</p>
    <h2>{L("Your rights", "你的权利", "你的權利")}</h2>
    <p>{L("You can ask to see, correct or delete your information by emailing", "如需查阅、更正或删除你的资料，请电邮至", "如需查閱、更正或刪除你的資料，請電郵至")} <a href="mailto:{EMAIL}">{EMAIL}</a>. {L("You can also complain to the Information Commissioner's Office (ico.org.uk).", "你也可以向英国信息专员办公室（ico.org.uk）投诉。", "你亦可向英國資訊專員辦公室（ico.org.uk）投訴。")}</p>
    <h2>{L("Photo credits", "图片来源", "圖片來源")}</h2>
    <ul class="credits">{creds}<li>{L("Map", "地图", "地圖")}: © OpenStreetMap contributors, OpenFreeMap, OpenMapTiles.</li></ul>
  </div>
</section>
</main>
'''
    out += footer(slug)
    return out


# ------------------------------------------------------------------ 404
def page_404():
    slug = "404.html"
    out = head(slug, "Page not found · One Immigration Solutions", "Page not found")
    out += header(slug)
    out += f'''<main id="main">
<section class="nf">
  <div class="wrap nf-in">
    {ring_svg("nf-ring")}
    <div>
      <h1>This page is off the circle</h1>
      <p class="lede" lang="zh-Hans">找不到这一页 · <span lang="zh-Hant-HK">找不到這一頁</span></p>
      <div class="actions"><a class="btn" href="{PFX}">Home</a><a class="btn btn-line" href="{PFX}sc/" lang="zh-Hans">简体主页</a><a class="btn btn-line" href="{PFX}zh/" lang="zh-Hant-HK">繁體主頁</a></div>
    </div>
  </div>
</section>
</main>
'''
    out += footer(slug)
    return out


# ------------------------------------------------------------------ write
def write(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    html = re.sub(r"[ \t]+\n", "\n", html)
    open(full, "w", encoding="utf-8").write(html)


if __name__ == "__main__":
    for LANG, (folder, _) in LANGS.items():
        PFX = "" if not folder else "../"
        write(folder + "index.html", page_index())
        write(folder + "services.html", page_services())
        write(folder + "about.html", page_about())
        write(folder + "contact.html", page_contact())
        write(folder + "privacy.html", page_privacy())
    LANG, PFX = "en", "/oneimmigration/"
    write("404.html", page_404())
    json.dump(CACHE, open(CACHE_F, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    open(os.path.join(ROOT, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")
    print("built", V)
