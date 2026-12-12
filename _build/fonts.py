"""Self-hosted web fonts. Run after editing Chinese text (no dependencies):

    python3 _build/pages.py && python3 _build/fonts.py

- Red Hat Display (500-800): headings and big numbers, Latin subset
- Atkinson Hyperlegible (400, 700): body text, Latin subset
- Noto Sans SC / Noto Sans TC (400, 700): only the Chinese characters the site uses (Google Fonts `text=`)
"""
import glob, html, os, re, urllib.parse, urllib.request

BUILD = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BUILD)
OUT = os.path.join(ROOT, "assets", "fonts")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
API = "https://fonts.googleapis.com/css2?"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA})).read()


def latin_src(css):
    for comment, block in re.findall(r"/\* ([\w-]+) \*/\s*@font-face \{(.*?)\}", css, re.S):
        if comment == "latin":
            return re.search(r"url\((.*?)\)", block).group(1)
    raise SystemExit("latin block not found")


def save(name, data):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name + ".woff2"), "wb").write(data)
    print(f"{name}.woff2  {len(data) // 1024} KB")


def cjk(folder):
    chars = set()
    files = glob.glob(os.path.join(ROOT, folder, "*.html")) + [os.path.join(ROOT, "assets", "site.js")]
    if folder == "zh":  # the English 404 links to both versions
        files.append(os.path.join(ROOT, "404.html"))
    for f in files:
        chars.update(ch for ch in html.unescape(open(f, encoding="utf-8").read()) if ord(ch) > 0x2E7F)
    chars.update("，。：；！？（）「」、·…年月日")
    return "".join(sorted(chars))


if __name__ == "__main__":
    save("red-hat-display", get(latin_src(get(API + "family=Red+Hat+Display:wght@500..800&display=swap").decode())))
    for w in (400, 700):
        save(f"atkinson-{w}", get(latin_src(get(API + f"family=Atkinson+Hyperlegible:wght@{w}&display=swap").decode())))
    for fam, folder, slug in (("Noto+Sans+SC", "sc", "noto-sans-sc"), ("Noto+Sans+TC", "zh", "noto-sans-tc")):
        text = cjk(folder)
        for w in (400, 700):
            css = get(API + f"family={fam}:wght@{w}&display=swap&text=" + urllib.parse.quote(text)).decode()
            save(f"{slug}-{w}", get(re.search(r"url\((.*?)\)", css).group(1)))
        print(folder, len(text), "characters")
