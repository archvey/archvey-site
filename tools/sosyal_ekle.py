"""Ana sayfalara "Sosyal medyada ARCHVEY" bölümünü ekler ve çerez tercihindeki üçüncü taraf içerik
açıklamasını günceller. Tekrar çalıştırmak zararsızdır (bölüm yenilenir)."""
import glob, html, os, re
from urllib.parse import quote

PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
FB = "https://www.facebook.com/profile.php?id=61596960942452"
IG = "https://www.instagram.com/archveyofficial/"
YT = "https://www.youtube.com/@ARCHVEYOFFICIAL"
E = lambda s: html.escape(s, quote=True)

T = {
 "tr": dict(baslik="Sosyal medyada ARCHVEY", alt="Sahadan son paylaşımlarımız. Bizi takip ederek projelerin ilerleyişini görebilirsiniz.",
            fb_izin="Facebook paylaşımlarını görmek için üçüncü taraf içeriğe izin vermeniz gerekiyor.", fb_goster="Paylaşımları göster",
            fb_ac="Facebook'ta aç", ig="Proje fotoğrafları ve saha videoları", ig_btn="Instagram'da takip et",
            yt="Uygulama videoları ve proje tanıtımları", yt_btn="YouTube kanalına git",
            cerez="İletişim sayfasındaki Google Haritalar ile Facebook, Instagram ve YouTube içerikleri. Bu hizmetler kendi politikalarına göre çerez yerleştirebilir."),
 "en": dict(baslik="ARCHVEY on social media", alt="Our latest posts from the field. Follow us to see how our projects progress.",
            fb_izin="To see our Facebook posts, please allow third-party content.", fb_goster="Show posts",
            fb_ac="Open on Facebook", ig="Project photos and site videos", ig_btn="Follow on Instagram",
            yt="Installation videos and project presentations", yt_btn="Visit our YouTube channel",
            cerez="Google Maps on the contact page, and Facebook, Instagram and YouTube content. These services may set cookies under their own policies."),
 "fr": dict(baslik="ARCHVEY sur les réseaux sociaux", alt="Nos dernières publications depuis le terrain. Suivez-nous pour voir l'avancement de nos projets.",
            fb_izin="Pour voir nos publications Facebook, veuillez autoriser les contenus tiers.", fb_goster="Afficher les publications",
            fb_ac="Ouvrir sur Facebook", ig="Photos de projets et vidéos de chantier", ig_btn="Suivre sur Instagram",
            yt="Vidéos de réalisation et présentations de projets", yt_btn="Voir notre chaîne YouTube",
            cerez="Google Maps sur la page contact, ainsi que les contenus Facebook, Instagram et YouTube. Ces services peuvent déposer des cookies selon leurs propres politiques."),
 "ar": dict(baslik="ARCHVEY على وسائل التواصل", alt="أحدث منشوراتنا من مواقع العمل. تابعنا لترى تقدّم مشاريعنا.",
            fb_izin="لعرض منشورات فيسبوك، يُرجى السماح بمحتوى الأطراف الثالثة.", fb_goster="عرض المنشورات",
            fb_ac="فتح على فيسبوك", ig="صور المشاريع وفيديوهات المواقع", ig_btn="تابعنا على إنستغرام",
            yt="فيديوهات التنفيذ وعروض المشاريع", yt_btn="زيارة قناتنا على يوتيوب",
            cerez="خرائط Google في صفحة الاتصال، ومحتوى فيسبوك وإنستغرام ويوتيوب. قد تضع هذه الخدمات ملفات تعريف الارتباط وفق سياساتها."),
}
ANA = {"tr": "index.html", "en": "en/index.html", "fr": "fr/index.html", "ar": "ar/index.html"}

IKON = {
 "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.5 1.6-1.5h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.3H7.4V14h2.7v8z"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM21.9 8.2c-.1-1.6-.4-3-1.6-4.2S17.4 2.2 15.8 2.1C14.1 2 9.9 2 8.2 2.1 6.6 2.2 5.2 2.5 4 3.7S2.2 6.6 2.1 8.2C2 9.9 2 14.1 2.1 15.8c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.7.1 5.9.1 7.6 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.7.1-5.9 0-7.6zM19.8 18a3 3 0 0 1-1.7 1.7c-1.2.5-4 .4-5.3.4s-4.1.1-5.3-.4A3 3 0 0 1 5.8 18c-.5-1.2-.4-4-.4-5.3s-.1-4.1.4-5.3A3 3 0 0 1 7.5 5.7c1.2-.5 4-.4 5.3-.4s4.1-.1 5.3.4a3 3 0 0 1 1.7 1.7c.5 1.2.4 4 .4 5.3s.1 4.1-.4 5.3z"/></svg>',
 "yt": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9L15.5 12z"/></svg>',
}


def bolum(L):
    t = T[L]
    fb_src = ("https://www.facebook.com/plugins/page.php?href=" + quote(FB, safe="") +
              "&tabs=timeline&width=500&height=560&small_header=true&adapt_container_width=true&hide_cover=false&show_facepile=false"
              + ("&locale=tr_TR" if L == "tr" else "&locale=fr_FR" if L == "fr" else "&locale=ar_AR" if L == "ar" else "&locale=en_GB"))
    return f'''<section class="section alt sosyal" id="sosyal"><!-- sosyal-medya -->
<div class="wrap"><div class="sl-head"><div><h2 class="sl-title">{E(t["baslik"])}</h2><p class="sl-sub">{E(t["alt"])}</p></div></div>
<div class="sosyal-grid">
  <div class="sosyal-fb map-gate" data-src="{E(fb_src)}" data-title="Facebook – ARCHVEY"><div class="map-ph"><span class="sm-ikon">{IKON["fb"]}</span><p>{E(t["fb_izin"])}</p><button class="btn btn-sm" data-cerez="harita">{E(t["fb_goster"])}</button><a class="small" href="{FB}" target="_blank" rel="noopener">{E(t["fb_ac"])}</a></div></div>
  <div class="sosyal-yan">
    <a class="card sosyal-kart" href="{IG}" target="_blank" rel="noopener"><span class="sm-ikon">{IKON["ig"]}</span><span><b>Instagram</b><small>@archveyofficial · {E(t["ig"])}</small></span><span class="more">{E(t["ig_btn"])} →</span></a>
    <a class="card sosyal-kart" href="{YT}" target="_blank" rel="noopener"><span class="sm-ikon">{IKON["yt"]}</span><span><b>YouTube</b><small>@ARCHVEYOFFICIAL · {E(t["yt"])}</small></span><span class="more">{E(t["yt_btn"])} →</span></a>
    <a class="card sosyal-kart" href="{FB}" target="_blank" rel="noopener"><span class="sm-ikon">{IKON["fb"]}</span><span><b>Facebook</b><small>ARCHVEY</small></span><span class="more">{E(t["fb_ac"])} →</span></a>
  </div>
</div></div></section><!-- /sosyal-medya -->'''


CSS = """
/* Sosyal medya bölümü */
.sosyal-grid{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:20px;align-items:start}
.sosyal-fb{height:560px;border-radius:var(--radius);background:#fff}
.sosyal-fb .map-ph{display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;padding:24px;max-width:380px}
.sosyal-yan{display:grid;gap:12px}
.sosyal-kart{display:grid;grid-template-columns:44px 1fr;gap:4px 14px;align-items:center;padding:18px 20px;text-decoration:none;color:var(--ink)}
.sosyal-kart small{display:block;color:var(--muted);font-size:.9rem;margin-top:2px}
.sosyal-kart .more{grid-column:2;font-size:.92rem}
.sm-ikon{display:inline-flex;width:44px;height:44px;border-radius:12px;background:var(--ink);color:#fff;align-items:center;justify-content:center}
.sm-ikon svg{width:24px;height:24px}
.map-ph .sm-ikon{background:#1877f2}
@media(max-width:900px){.sosyal-grid{grid-template-columns:1fr}.sosyal-fb{height:520px}}
"""


def calistir():
    for L, p in ANA.items():
        f = os.path.join(PUB, p)
        h = open(f, encoding="utf-8").read()
        h = re.sub(r'<section class="section alt sosyal" id="sosyal"><!-- sosyal-medya -->.*?<!-- /sosyal-medya -->', "", h, flags=re.S)
        i = h.rfind('<section class="cta-band">')
        assert i > 0, p
        h = h[:i] + bolum(L) + h[i:]
        open(f, "w", encoding="utf-8").write(h)
    # çerez tercih açıklaması (tüm sayfalar)
    n = 0
    for f in glob.glob(PUB + "/**/*.html", recursive=True):
        rel = os.path.relpath(f, PUB)
        top = rel.split(os.sep)[0]
        L = top if top in T else "tr"
        h = open(f, encoding="utf-8").read()
        h2 = re.sub(r'(<input type="checkbox" data-cat="harita"><span><b>[^<]*</b><br><small>)[^<]*(</small>)',
                    lambda m: m.group(1) + E(T[L]["cerez"]) + m.group(2), h)
        if h2 != h:
            open(f, "w", encoding="utf-8").write(h2); n += 1
    css = os.path.join(PUB, "assets/css/style.css")
    c = open(css, encoding="utf-8").read()
    if "/* Sosyal medya bölümü */" not in c:
        open(css, "a", encoding="utf-8").write(CSS)
    print("ana sayfalar güncellendi; çerez metni:", n, "sayfa")


if __name__ == "__main__":
    calistir()
