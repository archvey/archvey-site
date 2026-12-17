"""ARCHVEY blog oluşturucu.

Netlify her yayında bu betiği çalıştırır (netlify.toml). content/blog/*.json dosyalarındaki
yazılardan (yönetim panelinden girilir) Türkçe, İngilizce, Fransızca ve Arapça blog sayfalarını üretir:

  public/blog.html, public/blog-<slug>.html          (Türkçe)
  public/en/blog.html, public/en/blog-<slug>.html    (İngilizce)
  public/sitemap-blog.xml

Yalnızca Python'un standart kütüphanesini kullanır; ek paket gerekmez.
"""
import datetime as dt
import glob
import html
import json
import os
import re
import unicodedata

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(KOK, "public")
ICERIK = os.path.join(KOK, "content", "blog")
SITE = "https://www.archvey.com"
E = lambda s: html.escape(s or "", quote=True)

DIL = {
    "tr": dict(sablon="hakkimizda.html", dizin="", baslik="Blog", lead="Projelerimizden haberler, saha deneyimleri ve spor tesisleri üzerine yazılar.",
               bos="Yakında ilk yazılarımızı burada paylaşacağız.", oku="Devamını oku →", geri="← Tüm yazılar",
               ay=["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"],
               og="tr_TR", cta="Projeniz için teklif alın", teklif="teklif.html", desc="ARCHVEY blogu: stadyum, spor sahası, tribün ve çelik yapı projelerinden haberler ve yazılar."),
    "en": dict(sablon="en/about.html", dizin="en/", baslik="Blog", lead="News from our projects, lessons from the field and articles on sports facilities.",
               bos="Our first articles will be published here soon.", oku="Read more →", geri="← All posts",
               ay=["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
               og="en_GB", cta="Get a quote for your project", teklif="quote.html", desc="ARCHVEY blog: news and articles from stadium, sports pitch, grandstand and steel structure projects."),
    "fr": dict(sablon="fr/a-propos.html", dizin="fr/", baslik="Blog", lead="Actualités de nos projets, retours du terrain et articles sur les équipements sportifs.",
               bos="Nos premiers articles seront bientôt publiés ici.", oku="Lire la suite →", geri="← Tous les articles",
               ay=["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
               og="fr_FR", cta="Demandez un devis pour votre projet", teklif="devis.html", desc="Blog ARCHVEY : actualités et articles sur nos projets de stades, terrains de sport, tribunes et charpentes métalliques."),
    "ar": dict(sablon="ar/about.html", dizin="ar/", baslik="المدونة", lead="أخبار مشاريعنا ودروس من الميدان ومقالات عن المنشآت الرياضية.",
               bos="سننشر مقالاتنا الأولى هنا قريبًا.", oku="اقرأ المزيد ←", geri="→ جميع المقالات",
               ay=["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"],
               og="ar_AR", cta="اطلب عرض سعر لمشروعك", teklif="quote.html", desc="مدونة ARCHVEY: أخبار ومقالات عن مشاريع الاستادات والملاعب الرياضية والمدرجات والهياكل الفولاذية."),
}
DILLER = list(DIL)


# ------------------------------------------------------------------ markdown (yalın)
def _satir_ici(s):
    s = E(s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f'<img src="{m.group(2)}" alt="{m.group(1)}" loading="lazy">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + (' rel="noopener" target="_blank"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", s)
    s = re.sub(r"(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)", r"<em>\1</em>", s)
    return s


def md(metin):
    out, liste, para = [], None, []

    def bitir_para():
        if para:
            out.append("<p>" + "<br>".join(_satir_ici(x) for x in para) + "</p>")
            para.clear()

    def bitir_liste():
        nonlocal liste
        if liste:
            out.append(f"<{liste[0]}>" + "".join(f"<li>{_satir_ici(x)}</li>" for x in liste[1]) + f"</{liste[0]}>")
            liste = None

    for ham in (metin or "").replace("\r\n", "\n").split("\n"):
        s = ham.rstrip()
        if not s.strip():
            bitir_para(); bitir_liste(); continue
        m = re.match(r"^(#{1,4})\s+(.*)", s)
        if m:
            bitir_para(); bitir_liste()
            n = min(len(m.group(1)) + 1, 4)
            out.append(f"<h{n}>{_satir_ici(m.group(2))}</h{n}>"); continue
        m = re.match(r"^\s*[-*+]\s+(.*)", s) or None
        m2 = re.match(r"^\s*\d+[.)]\s+(.*)", s)
        if m or m2:
            bitir_para()
            tur = "ul" if m else "ol"
            if not liste or liste[0] != tur:
                bitir_liste(); liste = (tur, [])
            liste[1].append((m or m2).group(1)); continue
        if s.startswith(">"):
            bitir_para(); bitir_liste()
            out.append(f"<blockquote><p>{_satir_ici(s.lstrip('> '))}</p></blockquote>"); continue
        if re.match(r"^!\[[^\]]*\]\([^)]+\)$", s.strip()):
            bitir_para(); bitir_liste()
            out.append(f"<figure>{_satir_ici(s.strip())}</figure>"); continue
        bitir_liste()
        para.append(s.strip())
    bitir_para(); bitir_liste()
    return "\n".join(out)


def duz_metin(markdown, n=180):
    t = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", markdown or "")
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"[#*_>`-]", "", t)
    t = " ".join(t.split())
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def slugla(s):
    s = s.replace("ı", "i").replace("İ", "i").replace("ğ", "g").replace("Ğ", "g").replace("ş", "s").replace("Ş", "s")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:70] or "yazi"


# ------------------------------------------------------------------ yazıları oku
def yazilar():
    liste = []
    for f in sorted(glob.glob(os.path.join(ICERIK, "*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception as e:  # bozuk dosya yayını durdurmasın
            print("Atlandı:", f, e); continue
        V = {L: d.get(L, {}) for L in DILLER}
        tr = V["tr"]
        if tr.get("draft"):
            continue
        try:
            tarih = dt.datetime.fromisoformat(str(tr.get("date", ""))[:19].replace("Z", ""))
        except ValueError:
            tarih = dt.datetime.fromtimestamp(os.path.getmtime(f))
        kapak = next((V[L].get("cover") for L in DILLER if V[L].get("cover")), "")
        y = {"tarih": tarih, "kapak": kapak}
        for L, v in V.items():
            if v.get("title") and v.get("body"):
                y[L] = {"title": v["title"], "summary": v.get("summary") or duz_metin(v["body"]), "body": v["body"],
                        "slug": slugla(v["title"] if L != "ar" else (V["en"].get("title") or V["tr"].get("title") or v["title"]))}
        if any(L in y for L in DILLER):
            liste.append(y)
    liste.sort(key=lambda y: y["tarih"], reverse=True)
    # aynı adlı yazılar çakışmasın
    for L in DILLER:
        gorulen = {}
        for y in liste:
            if L in y:
                s = y[L]["slug"]
                if s in gorulen:
                    gorulen[s] += 1; y[L]["slug"] = f"{s}-{gorulen[s]}"
                else:
                    gorulen[s] = 1
    return liste


# ------------------------------------------------------------------ sayfa şablonu
def sayfa(L, dosya, karsilik, baslik, aciklama, govde, ld, gorsel=None):
    c = DIL[L]
    t = open(os.path.join(PUB, c["sablon"]), encoding="utf-8").read()
    sablon_dosya = os.path.basename(c["sablon"])
    i, j = t.find("<main"), t.find("</main>")
    bas, son = t[:i], t[j:]
    url = f"{SITE}/{c['dizin']}{dosya}"
    bas = re.sub(r"<title>.*?</title>", f"<title>{E(baslik)} | ARCHVEY</title>", bas, count=1, flags=re.S)
    bas = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(aciklama)}">', bas, count=1)
    bas = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(baslik)} | ARCHVEY">', bas, count=1)
    bas = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(aciklama)}">', bas, count=1)
    bas = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', bas, count=1)
    if gorsel:
        og = gorsel if gorsel.startswith("http") else SITE + gorsel
        bas = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{E(og)}">', bas, count=1)
    bas = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', bas, count=1)
    # hreflang: yalnızca karşılığı olan diller
    bas = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', "", bas)
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{DIL[l]["dizin"]}{d}">\n' for l, d in karsilik.items())
    if alt:
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}/{DIL["tr"]["dizin"]}{karsilik.get("tr", dosya)}">\n'
    bas = bas.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">\n' + alt.rstrip("\n"), 1)
    bas = re.sub(r'(<script type="application/ld\+json">.*?</script>)+',
                 "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld), bas, count=1, flags=re.S)
    # menü: Blog etkin
    bas = bas.replace(' aria-current="page"', "")
    bas = re.sub(r'(<li><a href="blog\.html")>', r'\1 aria-current="page">', bas, count=1)
    # dil seçici: karşılığı olan dilde aynı yazı, olmayanda o dilin ana sayfası
    adlar = {"tr": "Türkçe", "en": "English", "fr": "Français", "ar": "العربية"}
    ana = {"tr": "index.html", "en": "en/index.html", "fr": "fr/index.html", "ar": "ar/index.html"}
    geri = "" if L == "tr" else "../"
    linkler = ""
    for hl in ("tr", "en", "fr", "ar"):
        hedef = (DIL[hl]["dizin"] + karsilik[hl]) if hl in karsilik else ana[hl]
        cur = ' aria-current="true"' if hl == L else ""
        linkler += f'<a href="{geri}{hedef}" hreflang="{hl}" lang="{hl}" title="{adlar[hl]}"{cur}>{hl.upper()}</a>'
    bas = re.sub(r'(<div class="langs"[^>]*>).*?</div>', lambda m: m.group(1) + linkler + "</div>", bas, count=1, flags=re.S)
    open(os.path.join(PUB, c["dizin"] + dosya), "w", encoding="utf-8").write(bas + f'<main id="icerik">\n{govde}\n' + son)


def tarih_yaz(L, t):
    return f"{t.day} {DIL[L]['ay'][t.month - 1]} {t.year}"


def kapak_img(src, alt, buyuk=False):
    if not src:
        return ""
    return (f'<img src="{E(src)}" alt="{E(alt)}" ' + ('fetchpriority="high"' if buyuk else 'loading="lazy"') +
            ' decoding="async" onerror="this.parentNode.classList.add(\'broken\');this.remove()">')


def uret():
    liste = yazilar()
    harita = []
    for L in DILLER:
        c = DIL[L]
        benim = [y for y in liste if L in y]
        # liste sayfası
        if benim:
            kartlar = "".join(f'''<a class="card svc-card" href="blog-{y[L]['slug']}.html">
  <div class="photo card-img">{kapak_img(y['kapak'], y[L]['title'])}</div>
  <div class="svc-body"><span class="svc-group"><time datetime="{y['tarih']:%Y-%m-%d}">{tarih_yaz(L, y['tarih'])}</time></span>
  <h3>{E(y[L]['title'])}</h3><p>{E(y[L]['summary'])}</p><span class="more">{c['oku']}</span></div></a>''' for y in benim)
            icerik = f'<div class="grid grid-3">{kartlar}</div>'
        else:
            icerik = f'<p class="lead">{c["bos"]}</p>'
        govde = (f'<section class="page-head"><div class="wrap"><h1>{c["baslik"]}</h1>\n<p class="lead">{c["lead"]}</p></div></section>\n'
                 f'<section class="section"><div class="wrap">{icerik}</div></section>')
        ld = [{"@context": "https://schema.org", "@type": "Blog", "name": "ARCHVEY Blog", "url": f"{SITE}/{c['dizin']}blog.html", "inLanguage": L}]
        sayfa(L, "blog.html", {l: "blog.html" for l in DILLER}, c["baslik"], c["desc"], govde, ld)
        harita.append(f"{SITE}/{c['dizin']}blog.html")
        # yazı sayfaları
        for y in benim:
            v = y[L]
            karsilik = {l: f"blog-{y[l]['slug']}.html" for l in DILLER if l in y}
            kapak = f'<div class="photo blog-kapak">{kapak_img(y["kapak"], v["title"], True)}</div>' if y["kapak"] else ""
            govde = (f'<section class="page-head"><div class="wrap narrow"><p class="small"><a href="blog.html">{c["geri"]}</a></p>'
                     f'<h1>{E(v["title"])}</h1>\n<p class="lead">{E(v["summary"])}</p>'
                     f'<p class="small"><time datetime="{y["tarih"]:%Y-%m-%d}">{tarih_yaz(L, y["tarih"])}</time></p></div></section>\n'
                     f'<section class="section"><div class="wrap narrow">{kapak}<article class="prose blog-yazi">{md(v["body"])}</article>'
                     f'<p style="margin-top:2.5rem"><a class="btn" href="{c["teklif"]}">{c["cta"]}</a></p></div></section>')
            gorsel = y["kapak"] or None
            ld = [{"@context": "https://schema.org", "@type": "BlogPosting", "headline": v["title"], "description": v["summary"],
                   "datePublished": y["tarih"].strftime("%Y-%m-%d"), "inLanguage": L,
                   "image": [(gorsel if gorsel.startswith("http") else SITE + gorsel)] if gorsel else [],
                   "author": {"@type": "Organization", "name": "ARCHVEY"},
                   "publisher": {"@type": "Organization", "name": "ARCHVEY", "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/logo-tam-koyu.png"}},
                   "mainEntityOfPage": f"{SITE}/{c['dizin']}blog-{v['slug']}.html"}]
            sayfa(L, f"blog-{v['slug']}.html", karsilik, v["title"], v["summary"], govde, ld, gorsel)
            harita.append(f"{SITE}/{c['dizin']}blog-{v['slug']}.html")
    bugun = dt.date.today().isoformat()
    open(os.path.join(PUB, "sitemap-blog.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{u}</loc><lastmod>{bugun}</lastmod></url>" for u in harita) + "</urlset>\n")
    print(f"Blog: {len(liste)} yazı, {len(harita)} sayfa üretildi.")


def surum_ekle():
    """style.css ve main.js bağlantılarına içerik özetini ekler (?v=...). Böylece her yayında
    tarayıcılar önbellekteki eski dosya yerine yenisini yükler."""
    import hashlib
    ozet = {}
    for yol in ("assets/css/style.css", "assets/js/main.js", "assets/css/guides.css"):
        f = os.path.join(PUB, yol)
        if os.path.exists(f):
            ozet[yol] = hashlib.md5(open(f, "rb").read()).hexdigest()[:10]
    n = 0
    for f in glob.glob(os.path.join(PUB, "**", "*.html"), recursive=True):
        h = open(f, encoding="utf-8").read()
        y = h
        for yol, v in ozet.items():
            y = re.sub(r'(' + re.escape(yol) + r')(\?v=[0-9a-f]+)?(?=["\'])', r"\1?v=" + v, y)
        if y != h:
            open(f, "w", encoding="utf-8").write(y); n += 1
    print(f"Sürüm eklendi: {n} sayfa")


def menu_blog():
    """Fransızca ve Arapça sayfaların menüsüne (SSS'den önce) Blog bağlantısını ekler; tekrar çalıştırmak zararsızdır."""
    for dil, ad in (("fr", "Blog"), ("ar", "المدونة")):
        n = 0
        for f in glob.glob(os.path.join(PUB, dil, "**", "*.html"), recursive=True):
            h = open(f, encoding="utf-8").read()
            m = re.search(r'<nav[^>]*id=["\']ana-menu["\'].*?</ul>', h, flags=re.S)
            if not m or re.search(r'href=["\'][^"\']*blog(?:\.html)?["\']', m.group(0)):
                continue
            yeni = re.sub(r'<li><a href="((?:\.\./)*)faq\.html"', lambda k: f'<li><a href="{k.group(1)}blog.html">{ad}</a></li><li><a href="{k.group(1)}faq.html"', m.group(0), count=1)
            if yeni == m.group(0):  # rehber sayfaları: href='/fr/faq'
                yeni = re.sub(rf"<li><a href='/{dil}/faq'", f"<li><a href='/{dil}/blog.html'>{ad}</a></li><li><a href='/{dil}/faq'", m.group(0), count=1)
            if yeni != m.group(0):
                open(f, "w", encoding="utf-8").write(h[:m.start()] + yeni + h[m.end():]); n += 1
        print(f"{dil.upper()} menüsüne Blog eklendi: {n} sayfa")


if __name__ == "__main__":
    menu_blog()
    uret()
    surum_ekle()
