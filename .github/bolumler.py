"""YouTube kanalındaki yeni videoları TR ve EN sayfalardaki .bolumler listesine ekler.
Başlık düzeni: 'Bölüm N: Ad | Ep. N: Name'. Bu düzende olmayan yeni videolar 'Özel / Special' olarak eklenir.
Planlı, gizli ve liste dışı videolar akışta görünmediği için siteye de girmez.
Kullanım: python .github/bolumler.py [akis.xml]"""
import html, io, os, re, sys, time, urllib.request
import xml.etree.ElementTree as ET
from PIL import Image

KANAL = "UCVJ5Vmwp-QwmfWo6H_bD92w"
HARIC = {"WOKP1r3OmMw", "dPcRvr7pU7g"}      # tanıtım videoları: bölüm değil
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAYFA = {"index.html": ("Bölüm", "Özel", "izle"), "en/index.html": ("Episode", "Special", "watch")}
NS = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015"}


def indir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
                return r.read()
        except OSError as e:
            print("deneme", i + 1, url, e)
            if i + 1 == deneme:
                raise
            time.sleep(5 * (i + 1))


def temiz(s):
    s = re.sub(r"#\w+", "", s)
    s = "".join(c for c in s if not (ord(c) >= 0x1F000 or 0x2600 <= ord(c) <= 0x27BF or ord(c) in (0xFE0F, 0x200D)))
    return " ".join(s.split())


def kapak(vid):
    yol = f"{KOK}/img/bolum/{vid}.webp"
    if os.path.exists(yol):
        return
    try:
        ham = indir(f"https://i.ytimg.com/vi/{vid}/oardefault.jpg", 2)      # Shorts'un dikey kapağı
    except OSError:
        ham = indir(f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg")
    im = Image.open(io.BytesIO(ham)).convert("RGB")
    w = min(im.width, im.height * 9 // 16)
    x = (im.width - w) // 2
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    im.crop((x, 0, x + w, im.height)).resize((360, 640), Image.LANCZOS).save(yol, quality=82, method=6)


def kart(vid, etiket, ad, izle):
    ad = html.escape(ad)
    return (f'<li><a href="https://www.youtube.com/shorts/{vid}" data-video="{vid}" aria-label="{etiket}: {ad} – {izle}">'
            f'<img src="/img/bolum/{vid}.webp" width="360" height="640" loading="lazy" alt=""><span>{etiket}</span> <b>{ad}</b></a></li>\n')


def main():
    ham = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else indir(f"https://www.youtube.com/feeds/videos.xml?channel_id={KANAL}")
    V = []
    for e in ET.fromstring(ham).findall("a:entry", NS):
        vid = e.findtext("y:videoId", "", NS)
        if re.fullmatch(r"[\w-]{11}", vid) and vid not in HARIC:
            V.append((e.findtext("a:published", "", NS), vid, e.findtext("a:title", "", NS)))
    for f, (bolum, ozel, izle) in SAYFA.items():
        yol = f"{KOK}/{f}"
        t = eski = open(yol, encoding="utf-8").read()
        for _, vid, baslik in sorted(V):                # eskiden yeniye: en yeni en üste gelir
            if f'data-video="{vid}"' in t:
                continue
            p = [temiz(x) for x in baslik.split("|")]
            ad = p[0] if f == "index.html" else p[-1]
            m = re.match(r"(?:Bölüm|Ep\.?|Episode)\s*(\d+)\s*[:.–-]\s*(.+)", ad, re.I)
            kapak(vid)
            k = kart(vid, f"{bolum} {m[1]}", m[2], izle) if m else kart(vid, ozel, ad, izle)
            assert t.count('<ul class="bolumler">\n') == 1, f
            t = t.replace('<ul class="bolumler">\n', '<ul class="bolumler">\n' + k)
            print(f, "eklendi:", ad)
        if t != eski:
            open(yol, "w", encoding="utf-8").write(t)


main()
