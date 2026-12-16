"""Build systeme Raw HTML snippets for getsellhop.com from the sellhop-website pages (15 Dec 2026)."""
import re, pathlib
SRC = pathlib.Path("/home/claude/sellhop-website"); OUT = pathlib.Path("/home/claude/sellhop-systeme/out"); OUT.mkdir(exist_ok=True)
APP = "https://app.getsellhop.com/demo/sellhop/"
pages = {"index": SRC/"index.html", "features": SRC/"features.html", "pricing": SRC/"pricing.html", "demos": SRC/"demos.html",
         "support": SRC/"support.html", "privacy": "/tmp/privacy4.html", "security": "/tmp/security4.html", "terms": "/tmp/terms4.html"}
PATH = {"./": "/", "index": "/", "features": "/features", "pricing": "/pricing", "demos": "/demos", "support": "/support",
        "privacy": "/privacy", "security": "/security", "terms": "/terms"}
NOTIFY = '<a class="btn" href="/notify">Get notified</a>'
def clean_legal(name, s):
    if name == "privacy":
        s = s.replace(" [TO VERIFY, Quickmitts LLC: the report types and data read.]", "")
        s = re.sub(r'\s*<p>Providers that run parts of the service for Quickmitts LLC:[^<]*</p>', "", s)
        s = re.sub(r"\s*<p>For Quickmitts LLC's systems:[^<]*</p>", "", s)
        s = s.replace("<p>For Miller Market LLC's systems:</p>", "<p>For Miller Market LLC's systems (billing, Amazon Ads and the SellHop app):</p>")
    if name == "security":
        s = re.sub(r'\s*<h2>Quickmitts LLC systems</h2>\s*<p>\[TO VERIFY[^<]*</p>', "", s)
        s = re.sub(r'\s*<h2>Who can access production</h2>\s*<p>\[TO VERIFY[^<]*</p>', "", s)
    if name == "terms":
        s = re.sub(r' \[FOR COUNSEL:[^\]]*\]', "", s)
    assert "TO VERIFY" not in s and "FOR COUNSEL" not in s, name
    return s
for name, f in pages.items():
    s = pathlib.Path(f).read_text()
    s = clean_legal(name, s)
    styles = "\n".join(re.findall(r"(?s)<style>.*?</style>", s))
    body = re.search(r"(?s)<body[^>]*>(.*)</body>", s).group(1)
    body = re.sub(r"(?s)<script.*?</script>", lambda m: m.group(0), body)
    body = body.replace('src="assets/', f'src="{APP}')
    body = re.sub(r'href="(\./|index|features|pricing|demos|support|privacy|security|terms)(#[^"]*)?"', lambda m: f'href="{PATH[m.group(1)]}{m.group(2) or ""}"', body)
    body = re.sub(r'<span class="btn" aria-disabled="true" style="cursor:default">Opening soon</span>', NOTIFY, body)
    fonts = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">')
    wrapper_css = "<style>body{margin:0;background:#FFF7F2}</style>"
    snippet = fonts + wrapper_css + styles + body
    (OUT / f"{name}.rawhtml.html").write_text(snippet)
    print(name, len(snippet), "links:", sorted(set(re.findall(r'href="(/[^"]*)"', body))))

# notify page: top (nav + header) and bottom (footer) around a native systeme form
s = (OUT / "support.rawhtml.html").read_text()
head, rest = s.split('<header class="phead">', 1)
foot = "<footer" + rest.split("<footer", 1)[1]
top = head + ('<header class="phead"><div class="wrap"><div class="eyebrow">Opening soon</div>'
              '<h1>Get notified when <span>SellHop opens</span></h1>'
              '<p>Leave your email and we\'ll tell you the day SellHop opens: one email, no spam. '
              'You can unsubscribe with the link in any email. See our <a href="/privacy" style="color:var(--ui);font-weight:600">privacy policy</a>.</p>'
              '</div></header></div>')
(OUT / "notify_top.rawhtml.html").write_text(top)
(OUT / "notify_bottom.rawhtml.html").write_text(re.search(r"(?s)<style>.*", s[:s.index('<nav')]).group(0) if False else
    (s[:s.index('<nav')] + '<div class="sh">' + foot))
thanks = head + ('<header class="phead"><div class="wrap"><div class="eyebrow">You\'re on the list</div>'
                 '<h1>Thanks, <span>we\'ll be in touch</span></h1>'
                 '<p>We\'ll email you the day SellHop opens. In the meantime, click through the sample store: '
                 '<a href="https://app.getsellhop.com/app?demo=tour" style="color:var(--ui);font-weight:600">open the sample store</a>.</p>'
                 '</div></header>') + foot
(OUT / "thanks.rawhtml.html").write_text(thanks)
print("notify/thanks built", len(top), len(thanks))
