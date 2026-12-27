"""YouTube kanalındaki yeni videoları bolumler.json'a ekler, sayfaları sayfalar.py ile üretir.
Başlık düzeni: 'Bölüm N: Ad | Ep. N: Name'. Bu düzende olmayan yeni videolar 'Özel / Special' olur.
Açıklamanın ilk paragrafı Türkçe, ikincisi İngilizce özet sayılır; oyuncular 'Oyuncular / Cast:' satırından okunur.
Planlı, gizli ve liste dışı videolar akışta görünmediği için siteye de girmez.
Kullanım: python .github/bolumler.py [akis.xml]"""
import io, json, os, re, sys, time, unicodedata, urllib.request
import xml.etree.ElementTree as ET
from PIL import Image
import sayfalar as S

KANAL = "UCVJ5Vmwp-QwmfWo6H_bD92w"
HARIC = {"dPcRvr7pU7g"}      # eski iki karakterli tanışma videosu
NS = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}


def indir(url, deneme=4):
    for i in range(deneme):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
                return r.read()
        except OSError as h:
            print("deneme", i + 1, url, h)
            if i + 1 == deneme:
                raise
            time.sleep(5 * (i + 1))


def temiz(s):
    s = re.sub(r"#\w+", "", s)
    s = "".join(c for c in s if not (ord(c) >= 0x1F000 or 0x2600 <= ord(c) <= 0x27BF or ord(c) in (0xFE0F, 0x200D)))
    return " ".join(s.split())


def slug(s):
    s = unicodedata.normalize("NFKD", s.replace("ı", "i").replace("İ", "i").lower().replace("'", ""))
    return re.sub(r"[^a-z0-9]+", "-", s.encode("ascii", "ignore").decode()).strip("-")[:60].strip("-")


def kapak(vid):
    yol = f"{S.KOK}/img/bolum/{vid}.webp"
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


def oku(vid, tarih, baslik, acik):
    P = [temiz(x) for x in baslik.split("|")]
    oz = [temiz(x) for x in re.split(r"\n\s*\n", acik) if temiz(x) and not re.search(r"https?://|Cast:", x)]
    b = dict(id=vid, tarih=tarih, kim=[])
    for l, a, on in (("tr", P[0], "bolum"), ("en", P[-1], "ep")):
        m = re.match(r"(?:Bölüm|Ep\.?|Episode)\s*(\d+)\s*[:.–-]\s*(.+)", a, re.I)
        if m:
            b["no"] = int(m[1]); a = m[2]
        ozet = (oz[0] if l == "tr" else oz[min(1, len(oz) - 1)]) if oz else a
        b[l] = dict(ad=a, slug=(f"{on}-{m[1]}-" if m else "") + (slug(a) or vid.lower()), ozet=[ozet])
    c = re.search(r"Cast:(.*)", acik)
    b["kim"] = [k for k in S.KARAKTER if re.search(k, (c[1] if c else acik + baslik), re.I)]
    return b


def main():
    ham = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else indir(f"https://www.youtube.com/feeds/videos.xml?channel_id={KANAL}")
    B = json.load(open(S.JSON, encoding="utf-8"))
    var = {b["id"] for b in B}
    for x in ET.fromstring(ham).findall("a:entry", NS):
        vid = x.findtext("y:videoId", "", NS)
        if not re.fullmatch(r"[\w-]{11}", vid) or vid in HARIC | var:
            continue
        b = oku(vid, x.findtext("a:published", "", NS), x.findtext("a:title", "", NS), x.findtext("m:group/m:description", "", NS) or "")
        for l in ("tr", "en"):                  # aynı adlı iki video birbirinin sayfasını ezmesin
            if any(o[l]["slug"] == b[l]["slug"] for o in B):
                b[l]["slug"] += "-" + slug(vid)
        B.append(b)
        print("eklendi:", b["tr"]["ad"], "|", b["en"]["ad"])
    for b in B:
        kapak(b["id"])
    json.dump(B, open(S.JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    S.uret()


main()
