"""SSS sekmesi: Türkçe (sss.html) ve Arapça (ar/faq.html) sayfalarını üretir, tüm dillerde menüye
İletişim'in önüne SSS bağlantısını ekler. Bir kez çalıştırılır; tekrar çalıştırmak zararsızdır."""
import glob, html, json, os, re
PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
SITE = "https://www.archvey.com"
E = lambda s: html.escape(s, quote=True)

SORU = {
"tr": [
("Nasıl teklif alabilirim?", "Sahanın konumunu, yaklaşık ölçülerini ve birkaç fotoğrafını teklif formu veya WhatsApp üzerinden gönderin. İlk değerlendirme için bu yeterli; ardından keşif planlayıp ayrıntılı teklif hazırlıyoruz."),
("Ücretsiz ön değerlendirme nedir?", "Stadyumunuzun veya sahanızın fotoğraflarını ve ölçülerini gönderin. İnceleyip ligi veya CAF şartları için eksik olabilecek noktaları ve bunları gidermek için gereken işleri size bildiriyoruz. Ön değerlendirme ücretsizdir ve bağlayıcı değildir; resmi denetimin yerini tutmaz ve lisans onayını garanti etmez."),
("Bir stadyumun CAF lisansı için nelere ihtiyacı var?", "Başlıca altyapı başlıkları: oyun alanı, yedek güç kaynaklı aydınlatma, iki takım soyunma odası ve hakem odası, sağlık ve doping kontrol odaları, güvenli oturma ve çıkışlar, basın alanları. Kesin şartları ulusal federasyonunuz uygular."),
("Tribünüm kaç kişilik olur?", "Kullanılabilir uzunluğa ve derinliğe, sıra derinliğine ve merdiven sayısına bağlıdır. Kabaca, 60 m uzunluğunda 15 sıralı bir tribün yaklaşık 1.600 kişi alır. Kesin kapasite projede belirlenir."),
("Tribün sonradan büyütülebilir veya üzeri kapatılabilir mi?", "Evet, baştan buna göre tasarlanırsa. Modüler çelik tribünler büyütülebilir; çatısız bir tribün, sonradan çatı eklenebilecek şekilde yapılabilir."),
("Sahamın üzeri kapalı mı olmalı, açık mı?", "Sıcaklığa, yağmur mevsimine, akşam kullanımına ve tesisi günde kaç saat kullanmak istediğinize bağlıdır. Sıcak iklimlerde yanları açık, üstü kapalı bir çözüm çoğu zaman en iyi dengedir."),
("Suni çim saha kaç yıl dayanır?", "Düzenli kullanımda genellikle 8–10 yıl; iyi bakılan sahalar daha uzun dayanabilir. En büyük farkı kullanım yoğunluğu ve bakım yaratır."),
("Suni çiminiz FIFA Quality standardında mı?", "Futbol suni çim sistemlerimizi FIFA Quality standardına göre kuruyoruz. Belge, bitmiş sahanın yerinde test edilmesiyle alınır ve düzenli olarak yenilenmesi gerekir."),
("Atletizm pisti yapıyor musunuz?", "Evet. World Athletics şartlarına uygun atletizm pistleri ve diğer spor zeminlerini yapıyoruz."),
("Hangi ülkelerde çalışıyorsunuz?", "Türkiye, Afrika, Orta Doğu ve Avrupa'da anahtar teslim spor tesisleri yapıyoruz; Fransızca ve Arapça konuşan ülkelerdeki kulüp ve kurumlara kendi dillerinde hizmet veriyoruz."),
("Bir proje ne kadar sürer?", "Kapsama bağlıdır. Saha zemini veya aydınlatma çoğu zaman birkaç ayda teslim edilir; tribün veya kapalı saha önce proje ve onay gerektirir. Teklifle birlikte iş programını da veriyoruz."),
("Projenin tamamını üstleniyor musunuz?", "Evet. Keşif, tasarım, mühendislik, tedarik, uygulama ve teslimi tek muhatapla üstlenebiliyor, teslimden sonra bakımı da yapabiliyoruz."),
],
"ar": [
("كيف أحصل على عرض سعر؟", "أرسل لنا موقع الملعب وأبعاده التقريبية وبعض الصور عبر نموذج طلب العرض أو واتساب. هذا يكفي لتقييم أولي، ثم نرتب زيارة معاينة ونعدّ عرضًا مفصلًا."),
("ما هو التقييم الأولي المجاني؟", "أرسل لنا صور ملعبك أو استادك وأبعاده. نراجعها ونخبرك بالنقاط التي قد تنقص لمتطلبات دوريك أو الاتحاد الأفريقي (CAF)، وبالأعمال اللازمة لاستكمالها. التقييم الأولي مجاني وغير ملزم، ولا يغني عن التفتيش الرسمي ولا يضمن الموافقة على الترخيص."),
("ما الذي يحتاجه الاستاد لترخيص CAF؟", "أهم بنود البنية التحتية: أرضية اللعب، والإضاءة مع مصدر طاقة احتياطي، وغرفتا ملابس للفريقين وغرفة للحكام، وغرف الإسعاف والكشف عن المنشطات، ومقاعد ومخارج آمنة، ومرافق الإعلام. ويطبّق اتحادك الوطني المتطلبات الدقيقة."),
("كم مقعدًا سيتسع المدرج؟", "يعتمد ذلك على الطول والعمق المتاحين وعمق الصف وعدد الممرات. وكتقدير تقريبي، يتسع مدرج بطول 60 م و15 صفًا لنحو 1,600 مقعد. وتُحدَّد السعة النهائية في التصميم."),
("هل يمكن توسيع المدرج أو تسقيفه لاحقًا؟", "نعم، إذا صُمّم لذلك من البداية. يمكن توسيع المدرجات الفولاذية المعيارية، ويمكن بناء المدرج المكشوف بحيث يُضاف إليه سقف لاحقًا."),
("هل يجب أن يكون ملعبي مغطى أم مكشوفًا؟", "يعتمد ذلك على الحرارة وموسم الأمطار والاستخدام المسائي وعدد ساعات تشغيل المنشأة. في المناخات الحارة يكون السقف مع جوانب مفتوحة غالبًا أفضل توازن."),
("كم يدوم ملعب العشب الصناعي؟", "عادةً من 8 إلى 10 سنوات مع الاستخدام المنتظم، وقد تدوم الملاعب المعتنى بها مدة أطول. ويصنع الاستخدام والصيانة الفارق الأكبر."),
("هل عشبكم الصناعي بمعيار FIFA Quality؟", "ننفّذ أنظمة العشب الصناعي لكرة القدم وفق معيار FIFA Quality. وتُمنح الشهادة باختبار الملعب المكتمل في الموقع، ويجب تجديدها بانتظام."),
("هل تنفّذون مضامير ألعاب القوى؟", "نعم. ننفّذ مضامير ألعاب القوى المطابقة لمتطلبات World Athletics، إضافة إلى أرضيات رياضية أخرى."),
("في أي دول تعملون؟", "ننفّذ منشآت رياضية متكاملة في تركيا وأفريقيا والشرق الأوسط وأوروبا، ونخدم الأندية والمؤسسات في الدول الناطقة بالعربية والفرنسية بلغتها."),
("كم يستغرق المشروع؟", "يعتمد على نطاق العمل. غالبًا ما تُسلَّم أرضية الملعب أو الإضاءة خلال بضعة أشهر، أما المدرج أو الملعب المغطى فيحتاجان أولًا إلى التصميم والموافقات. نقدّم لك الجدول الزمني مع العرض."),
("هل تتولّون المشروع كاملًا؟", "نعم. يمكننا تولّي المعاينة والتصميم والهندسة والتوريد والتنفيذ والتسليم مع جهة تواصل واحدة، والصيانة بعد التسليم."),
],
}
SAYFA = {
 "tr": dict(dosya="sss.html", sablon="hakkimizda.html", baslik="Sıkça Sorulan Sorular", menu="SSS",
            lead="En çok duyduğumuz sorulara kısa cevaplar. Sorunuz burada yoksa bize yazın.",
            desc="ARCHVEY hakkında sıkça sorulan sorular: teklif, stadyum lisansı, tribün kapasitesi, suni çim ömrü, proje süresi ve daha fazlası.",
            cta=("Sorunuz mu var?", "Sahanızın konumunu ve yaklaşık ölçülerini gönderin; size dönelim.", "Teklif iste", "teklif.html")),
 "ar": dict(dosya="faq.html", sablon="ar/about.html", baslik="الأسئلة الشائعة", menu="الأسئلة الشائعة",
            lead="إجابات قصيرة عن الأسئلة التي نسمعها كثيرًا. إن لم تجد سؤالك هنا فراسلنا.",
            desc="الأسئلة الشائعة عن ARCHVEY: عروض الأسعار وترخيص الاستادات وسعة المدرجات وعمر العشب الصناعي ومدة المشاريع.",
            cta=("هل لديك سؤال؟", "أرسل لنا موقع ملعبك وأبعاده التقريبية وسنعود إليك.", "اطلب عرض سعر", "quote.html")),
}
MENU = {"tr": ("sss.html", "SSS", "iletisim.html"), "en": ("faq.html", "FAQ", "contact.html"),
        "fr": ("faq.html", "FAQ", "contact.html"), "ar": ("faq.html", "الأسئلة الشائعة", "contact.html")}
FAQ_URL = {"tr": "sss.html", "en": "en/faq.html", "fr": "fr/faq.html", "ar": "ar/faq.html"}


def uret(L):
    c = SAYFA[L]
    t = open(os.path.join(PUB, c["sablon"]), encoding="utf-8").read()
    i, j = t.find("<main"), t.find("</main>")
    bas, son = t[:i], t[j:]
    url = f"{SITE}/{FAQ_URL[L]}"
    bas = re.sub(r"<title>.*?</title>", f"<title>{E(c['baslik'])} | ARCHVEY</title>", bas, count=1, flags=re.S)
    for ad in ("description",):
        bas = re.sub(rf'<meta name="{ad}" content="[^"]*">', f'<meta name="{ad}" content="{E(c["desc"])}">', bas, count=1)
    bas = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{E(c["baslik"])} | ARCHVEY">', bas, count=1)
    bas = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{E(c["desc"])}">', bas, count=1)
    bas = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', bas, count=1)
    bas = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', bas, count=1)
    bas = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', "", bas)
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{u}">\n' for l, u in FAQ_URL.items())
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}/sss.html">'
    bas = bas.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">\n{alt}', 1)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SORU[L]]}
    bas = re.sub(r'(<script type="application/ld\+json">.*?</script>)+', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>', bas, count=1, flags=re.S)
    geri = "" if L == "tr" else "../"
    adlar = {"tr": "Türkçe", "en": "English", "fr": "Français", "ar": "العربية"}
    linkler = "".join(f'<a href="{geri}{FAQ_URL[l]}" hreflang="{l}" lang="{l}" title="{adlar[l]}"' + (' aria-current="true"' if l == L else "") + f">{l.upper()}</a>" for l in FAQ_URL)
    bas = re.sub(r'(<div class="langs"[^>]*>).*?</div>', lambda m: m.group(1) + linkler + "</div>", bas, count=1, flags=re.S)
    bas = bas.replace(' aria-current="page"', "")
    sorular = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in SORU[L])
    h2, p, btn, href = c["cta"]
    govde = (f'<main id="icerik">\n<section class="page-head"><div class="wrap"><h1>{E(c["baslik"])}</h1>\n<p class="lead">{E(c["lead"])}</p></div></section>\n'
             f'<section class="section"><div class="wrap narrow"><div class="faq">{sorular}</div></div></section>\n'
             f'<section class="section alt"><div class="wrap narrow"><h2 class="sl-title">{E(h2)}</h2><p>{E(p)}</p>'
             f'<p><a class="btn" href="{href}">{E(btn)}</a> <a class="btn btn-wa" href="https://wa.me/905416895670" rel="noopener" target="_blank">WhatsApp</a></p></div></section>\n')
    open(os.path.join(PUB, FAQ_URL[L]), "w", encoding="utf-8").write(bas + govde + son)


def menu():
    n = 0
    for f in glob.glob(PUB + "/**/*.html", recursive=True):
        p = os.path.relpath(f, PUB)
        top = p.split(os.sep)[0]
        if top in ("ka", "teklif", "admin", "assets") or p.startswith(("en/quote/", "fr/devis/", "ar/quote/")):
            continue
        L = top if top in ("en", "fr", "ar") else "tr"
        hedef, ad, iletisim = MENU[L]
        h = open(f, encoding="utf-8").read()
        i = h.find('id="ana-menu"')
        if i < 0:
            continue
        ul = re.search(r"<ul>.*?</ul>", h[i:], re.S)
        if not ul or (">" + ad + "</a>") in ul.group(0):
            continue
        # İletişim bağlantısı (göreli veya /xx/contact gibi mutlak)
        m = re.search(r"<li><a href=(['\"])([^'\"]*?)(" + re.escape(iletisim) + r"|contact|iletisim)\1[^>]*>[^<]*</a></li>", ul.group(0))
        if not m:
            print("İletişim bulunamadı:", p); continue
        q, onek = m.group(1), m.group(2)
        if onek.startswith("/"):
            link = "/" + FAQ_URL[L].replace(".html", "") if L != "tr" else "/sss.html"
        else:
            link = onek + hedef
        cur = ' aria-current="page"' if os.path.normpath(p) == os.path.normpath(FAQ_URL[L]) else ""
        yeni_ul = ul.group(0).replace(m.group(0), f"<li><a href={q}{link}{q}{cur}>{ad}</a></li>" + m.group(0), 1)
        h = h[:i + ul.start()] + yeni_ul + h[i + ul.end():]
        open(f, "w", encoding="utf-8").write(h); n += 1
    print("menüye SSS eklendi:", n)


def dil_duzelt():
    # rehber paketindeki EN/FR SSS sayfalarının dil seçicisi: TR ve AR SSS sayfalarına
    for f in ("en/faq.html", "fr/faq.html"):
        p = os.path.join(PUB, f)
        h = open(p, encoding="utf-8").read()
        h = h.replace("<a href='/' hreflang='tr'", "<a href='/sss.html' hreflang='tr'").replace("<a href='/ar/' hreflang='ar'", "<a href='/ar/faq.html' hreflang='ar'")
        h = re.sub(r'(<link rel="alternate" hreflang="fr" href="[^"]*">)', r'\1' + f'\n<link rel="alternate" hreflang="tr" href="{SITE}/sss.html">\n<link rel="alternate" hreflang="ar" href="{SITE}/ar/faq.html">', h, count=1) if 'hreflang="tr"' not in h else h
        open(p, "w", encoding="utf-8").write(h)


uret("tr"); uret("ar"); dil_duzelt(); menu()
