"""Sayfa metinleri. Her sayfa tek bir arama niyetini hedefler; aynı ifade iki sayfada hedeflenmez."""

YAYIN = "2026-12-27"

# ---- karakterler: ad -> dil -> (başlık, açıklama, giriş, [(alt başlık, paragraf)...])
KARAKTER = {
    "bublo": {
        "tr": ("Bublo: her şeye şaşıran turkuaz karakter | Damzey Moods",
               "Damzey Moods'un turkuaz karakteri Bublo'yla tanışın: meraklı, heyecanlı ve biraz telaşlı. Bölümleri ve ücretsiz boyama sayfası burada.",
               "Bublo, Damzey Moods'un turkuaz karakteri. Gözleri hep kocaman, ağzı hep açık; çünkü onun için her gün ilk kez görülen şeylerle dolu.",
               [("Bublo nasıl biri?", "Meraklı, heyecanlı ve biraz telaşlı. Bir kurabiye görünce önce yer, sonra düşünür. Dans ederken tökezler, korkunca tavana kadar sıçrar. Kalbi de yumuşaktır: Hangisi Gerçek? bölümünün sonunda atkısını kapıya gelen kardan adama verir."),
                ("Onu nasıl tanırsın?", "Yuvarlak turkuaz gövdesi, başının sağ üstündeki kalın kıvrık tutamı, kocaman gözleri ve açık yeşil karnıyla.")]),
        "en": ("Bublo: the turquoise character who's always surprised | Damzey Moods",
               "Meet Bublo from Damzey Moods: curious, excitable and a little panicky. Watch Bublo's episodes and print a free coloring page.",
               "Bublo is the turquoise one. Eyes wide, mouth open: to Bublo, every day is full of things nobody has ever seen before.",
               [("What is Bublo like?", "Curious, excitable and a little panicky. Bublo eats the cookie first and thinks about it later, trips while dancing, and jumps all the way to the ceiling when startled. There is a soft heart in there too: at the end of Which One Is Real?, Bublo gives a scarf to the snowman at the door."),
                ("How do you spot Bublo?", "Look for the round turquoise body, the thick curved tuft at the top right, the huge eyes and the pale mint belly.")]),
    },
    "zumbi": {
        "tr": ("Zumbi: hep bir planı olan turuncu karakter | Damzey Moods",
               "Kurnaz, inatçı ve kendinden emin: Damzey Moods'un turuncu karakteri Zumbi. Dedektifliğini izleyin, boyama sayfasını ücretsiz indirin.",
               "Zumbi turuncu, kurnaz ve kendinden emin. Tek kaşı kalktıysa aklında bir plan var demektir.",
               [("Zumbi nasıl biri?", "İnatçı, hesapçı ve biraz gösterişçi. Hangisi Gerçek? bölümünde büyüteci kapıp dedektif olur, üç test hazırlar ama ipuçlarını yanlış okur. Planları çoğu zaman tutmaz; o yine de bir sonrakini kurmaya başlar."),
                ("Onu nasıl tanırsın?", "Armuda benzeyen turuncu gövdesi, pürüzsüz başı, havada duran tek kaşı ve sinsi gülümsemesiyle.")]),
        "en": ("Zumbi: the orange character with a plan | Damzey Moods",
               "Sly, stubborn and supremely confident: meet Zumbi, the orange schemer of Damzey Moods. Watch the episodes and print a free coloring page.",
               "Zumbi is orange, sly and very sure of himself. If one eyebrow is up, a plan is under way.",
               [("What is Zumbi like?", "Stubborn, scheming and a bit of a show-off. In Which One Is Real?, Zumbi grabs a magnifying glass, turns detective and runs three tests, then reads every clue the wrong way. The plans rarely work. The next one is always ready."),
                ("How do you spot Zumbi?", "A pear-shaped orange body, a smooth head, one raised eyebrow and that sly little smile.")]),
    },
    "yuppi": {
        "tr": ("Yuppi: enerjisi bitmeyen sarı karakter | Damzey Moods",
               "Neşeli, gürültülü ve yerinde duramayan Yuppi'yle tanışın. Damzey Moods'un sarı karakterinin tanıtım videosu ve boyama sayfası.",
               "Yuppi sarı, neşeli ve gürültülü. Bir yerde duruyorsa muhtemelen zıplamak üzeredir.",
               [("Yuppi nasıl biri?", "Sevinci içinde tutamaz. Tanıtım videosunda üç kez zıplar, havada bir tur döner ve üstüne konfeti yağar. Kötü bir gün geçiren birinin yanına oturtulacak ilk arkadaş odur."),
                ("Onu nasıl tanırsın?", "Üçgen gövdesi, tepesindeki yuvarlak topuzu, havadaki kolları ve kocaman açık ağzıyla.")]),
        "en": ("Yuppi: the yellow character who never stops | Damzey Moods",
               "Meet Yuppi, the cheerful, loud, always-moving yellow character of Damzey Moods. Watch the intro video and print a free coloring page.",
               "Yuppi is yellow, cheerful and loud. If Yuppi is standing still, a jump is probably coming.",
               [("What is Yuppi like?", "Joy never stays inside for long. In the intro video Yuppi jumps three times, spins in mid-air and gets showered with confetti. This is the friend you seat next to someone who is having a bad day."),
                ("How do you spot Yuppi?", "A triangle-shaped body, a round bun on top, arms in the air and a big open mouth.")]),
    },
    "dozi": {
        "tr": ("Dozi: her yerde uyuyan mor karakter | Damzey Moods",
               "Çalar saatin bile uyandıramadığı mor karakter Dozi. Damzey Moods'un uykucusunu izleyin, boyama sayfasını ücretsiz indirin.",
               "Dozi mor, yumuşak ve hep uykulu. Çalar saat bile işe yaramaz.",
               [("Dozi nasıl biri?", "Her yerde, her an uyuyabilir. Tanıtım videosunda tepesinde çalar saat çalar; Dozi tek gözünü aralar, saati susturur ve uykusuna döner. Hangisi Gerçek? bölümündeki büyük gizemi de baştan sona uyuyarak geçirir."),
                ("Onu nasıl tanırsın?", "Yana sarkan uzun mor başlığı, yarı kapalı göz kapakları ve çevresinde uçuşan Z harfleriyle.")]),
        "en": ("Dozi: the purple character who naps anywhere | Damzey Moods",
               "Not even an alarm clock can wake Dozi, the sleepy purple character of Damzey Moods. Watch the episodes and print a free coloring page.",
               "Dozi is purple, soft and always sleepy. Alarm clocks don't help.",
               [("What is Dozi like?", "Dozi can nap anywhere, any time. In the intro video an alarm clock goes off right beside him; he opens one eye, silences it and goes straight back to sleep. He also sleeps through the entire mystery in Which One Is Real?"),
                ("How do you spot Dozi?", "The long purple tip that droops to one side, the half-closed eyelids and the Zs floating around.")]),
    },
    "fasu": {
        "tr": ("Fasu: hiç acele etmeyen yeşil karakter | Damzey Moods",
               "Sakin, sabırlı ve halinden memnun: Damzey Moods'un yeşil karakteri Fasu. Tanıtım videosu ve ücretsiz boyama sayfası.",
               "Fasu yeşil, sakin ve halinden memnun. Dünya koşarken o oturup izler.",
               [("Fasu nasıl biri?", "Hiç acele etmez. Tanıtım videosunda çevresinden toplar uçar, biri kafasına konar; Fasu yalnızca yukarı bakar, gözünü kırpar ve gülümser. Telaşlı arkadaşların en çok yanında durmak istediği karakterdir."),
                ("Onu nasıl tanırsın?", "Fasulyeye benzeyen yeşil gövdesi, önünde duran yuvarlak kolları ve küçük gülümsemesiyle.")]),
        "en": ("Fasu: the green character who's never in a hurry | Damzey Moods",
               "Calm, patient and perfectly content: meet Fasu, the green character of Damzey Moods. Watch the intro video and print a free coloring page.",
               "Fasu is green, calm and perfectly content. The world runs; Fasu sits and watches.",
               [("What is Fasu like?", "Never in a hurry. In the intro video balls fly past on every side and one lands on Fasu's head. Fasu looks up, blinks and smiles. That's all. Every panicky friend needs someone like this nearby."),
                ("How do you spot Fasu?", "A green, bean-shaped body, round arms resting in front and a tiny smile.")]),
    },
    "sorbi": {
        "tr": ("Sorbi: her konuda sorusu olan pembe karakter | Damzey Moods",
               "Baloncuğa bile soru soran pembe karakter Sorbi. Damzey Moods'un meraklısını tanıyın, boyama sayfasını ücretsiz indirin.",
               "Sorbi pembe, dikkatli ve soru dolu. Bir cevap bulduğunda aklına iki yeni soru gelir.",
               [("Sorbi nasıl biri?", "Her şeyi yakından incelemek ister. Tanıtım videosunda bir sabun baloncuğuna başını sağa sola eğerek bakar, sonra dayanamayıp dokunur. Baloncuk patlar, Sorbi önce şaşırır, sonra sevinçten zıplar."),
                ("Onu nasıl tanırsın?", "Köşeli pembe gövdesi, yana kıvrılan yuvarlak tepesi ve hep bir şeye takılmış bakışlarıyla.")]),
        "en": ("Sorbi: the pink character with all the questions | Damzey Moods",
               "Sorbi has a question about everything, even bubbles. Meet the curious pink character of Damzey Moods and print a free coloring page.",
               "Sorbi is pink, observant and full of questions. Every answer brings two new ones.",
               [("What is Sorbi like?", "Sorbi wants a closer look at everything. In the intro video that means a soap bubble: head tilted left, head tilted right, and finally one careful poke. Pop! Shock first, then a happy little jump."),
                ("How do you spot Sorbi?", "A squarish pink body, a round top that curls to one side and eyes fixed on something interesting.")]),
    },
}

# ---- bölümler: YouTube açıklamasına ek, elle yazılmış anlatım (anahtar: video kimliği)
BOLUM_EK = {
    "I1abEmTW4h4": {
        "sure": "PT1M0S",
        "tr": ["Saat 23.58. Zumbi kapıyı açar ve dışarıda, içeridekinin tıpatıp aynısı bir Bublo durur. Zumbi büyütecini alır ve üç test yapar: dans, kurabiye ve sıcak çay.",
               "İpuçları aslında ortada: Biri kurabiyeyi hemen yer, öteki üfleyip soğutur. Biri çayı içer, öteki kaçar ve arkasında su izi bırakır. Zumbi yine de yanlış Bublo'yu suçlar. Doğruyu onlardan önce bulabilir misin?"],
        "sor": ["Soğuktan gelen Bublo neden sıcak çaydan kaçtı?", "Zumbi yanlış kişiyi suçlayınca Bublo ne hissetti?", "Sen olsan dördüncü test ne olurdu?"],
        "en": ["It's 11:58 pm. Zumbi opens the door and finds another Bublo outside, identical to the one indoors. Out comes the magnifying glass, and three tests: a dance, a cookie and a cup of hot tea.",
               "The clues are all there. One Bublo eats the cookie at once, the other blows on it to cool it down. One drinks the tea, the other backs away and leaves a trail of water. Zumbi still accuses the wrong Bublo. Can you solve it first?"],
        "ask": ["Why did the Bublo from outside run away from hot tea?", "How did Bublo feel when Zumbi blamed the wrong one?", "What would your fourth test be?"],
    },
    "wwU7Cc3PP7o": {
        "sure": "PT33S",
        "tr": ["Her hıçkırık Bublo'yu biraz daha yükseğe fırlatır. Zumbi önce güler, sonra yardım etmeye karar verip bir bardak su getirir."],
        "sor": ["Seni hıçkırık tutunca ne yaparsın?", "Zumbi'nin gülmesi Bublo'ya ne hissettirmiş olabilir?"],
        "en": ["Every hiccup sends Bublo a little higher. Zumbi laughs at first, then decides to help and brings a glass of water."],
        "ask": ["What do you do when you get the hiccups?", "How might Bublo feel when Zumbi laughs?"],
    },
    "WOKP1r3OmMw": {
        "sure": "PT48S",
        "tr": ["Altı karakter sırayla sahneye çıkar. Bublo'nun kutusundan yaylı bir yıldız fırlar, Zumbi düğmeye basıp kendine kurabiye indirir, Dozi çalar saati susturur, Yuppi konfeti altında döner, Fasu'nun kafasına top konar, Sorbi bir baloncuğu inceler. Tek kelime konuşma yok."],
        "sor": ["Sen bugün hangisi gibisin?", "En çok hangisiyle arkadaş olmak isterdin?"],
        "en": ["Six characters take the stage one by one. A spring-loaded star pops out of Bublo's box, Zumbi pushes a button and orders a cookie, Dozi silences an alarm clock, Yuppi spins under confetti, a ball lands on Fasu's head and Sorbi investigates a bubble. Not a word is spoken."],
        "ask": ["Which one are you like today?", "Which one would you like as a friend?"],
    },
}

# ---- rehber ve diğer sayfalar: anahtar -> dil -> (yol, başlık, açıklama, h1, gövde html)
SAYFA = {
    "duygular": {
        "tr": ("rehber/cocuklara-duygular-nasil-anlatilir/",
               "Çocuklara duygular nasıl anlatılır? Evde 6 basit yol",
               "Okul öncesi çocuklara duyguları anlatmak için evde uygulanabilecek 6 basit yol: adını koymak, yüz okumak, birlikte çizgi film izlemek ve daha fazlası.",
               "Çocuklara duygular nasıl anlatılır?",
               """<p class="giris">Kısa cevap: Duyguyu o anda, basit bir kelimeyle adlandırarak. "Balonun patladı, üzüldün" cümlesi, uzun bir açıklamadan daha çok işe yarar. Aşağıda evde deneyebileceğiniz altı yol var.</p>
<h2>1. Duygunun adını koyun</h2>
<p>Küçük çocuk ne hissettiğini bilir ama kelimesini bilmeyebilir. Gördüğünüzü söyleyin: "Kaşların çatıldı, kızmış gibisin." Yanılırsanız sorun değil, sizi düzeltmesi de bir konuşmadır.</p>
<h2>2. Az kelimeyle başlayın</h2>
<p>Mutlu, üzgün, kızgın ve korkmuş başlangıç için yeter. Bunlar oturunca şaşkın, sabırsız, kıskanç ve utanmış gibi ara tonları ekleyin.</p>
<h2>3. Yüz okuma oyunu oynayın</h2>
<p>Sırayla bir yüz ifadesi yapın, öteki tahmin etsin. Ayna karşısında kaşların, gözlerin ve ağzın nasıl değiştiğine bakın. Karakterlerle de oynayabilirsiniz: <a href="/karakterler/bublo/">Bublo</a> şaşırınca ağzı açılır, <a href="/karakterler/zumbi/">Zumbi</a> plan yaparken tek kaşı kalkar.</p>
<h2>4. Sözsüz bir çizgi film izleyip durdurun</h2>
<p>Konuşma olmayınca çocuk, olanı yüzlerden ve hareketlerden anlamak zorunda kalır. Videoyu bir yerde durdurup sorun: "Sence şimdi ne hissediyor? Nereden anladın?" <a href="/bolumler/bolum-1-hangisi-gercek/">Hangisi Gerçek?</a> bölümünde Bublo'nun haksız yere suçlandığı an bunun için uygun.</p>
<h2>5. Duyguya izin verin, davranışa sınır koyun</h2>
<p>"Kızabilirsin ama vuramazsın" cümlesi ikisini birbirinden ayırır. Duygunun kendisi yanlış değildir; onunla ne yaptığımızı öğreniriz.</p>
<h2>6. Kendi duygunuzu da söyleyin</h2>
<p>"Bugün yoruldum, biraz sabırsızım" demek, büyüklerin de hissettiğini ve bunun söylenebildiğini gösterir.</p>
<h2>Birlikte yapılacak kısa bir etkinlik</h2>
<p><a href="/boyama/">Boyama sayfalarını</a> yazdırın ve şunu sorun: "Bugün hangi karakter gibisin?" Çocuk seçtiği karakteri boyarken nedenini anlatsın. Doğru cevap yok.</p>
<p class="not">Bu yazı genel öneriler içerir, uzman görüşünün yerini tutmaz. Çocuğunuzun duyguları günlük hayatını uzun süre zorlaştırıyorsa bir çocuk gelişimi uzmanına veya hekiminize danışın.</p>"""),
        "en": ("en/guides/talking-to-kids-about-feelings/",
               "How to talk to kids about feelings: 6 simple ways",
               "Six simple ways to talk about feelings with preschoolers at home: name the feeling, read faces, pause a wordless cartoon together and more.",
               "How to talk to kids about feelings",
               """<p class="giris">The short answer: name the feeling in the moment, in plain words. "Your balloon popped. You're sad." does more than a long explanation. Here are six ways to try at home.</p>
<h2>1. Name the feeling</h2>
<p>A young child knows how something feels but may not have the word for it. Say what you see: "Your eyebrows are down. You look angry." If you guess wrong, being corrected is a conversation too.</p>
<h2>2. Start with a few words</h2>
<p>Happy, sad, angry and scared are plenty to begin with. Once those are familiar, add in-between ones such as surprised, impatient, jealous and embarrassed.</p>
<h2>3. Play a face-reading game</h2>
<p>Take turns making a face while the other guesses. Use a mirror and look at what the eyebrows, eyes and mouth do. Characters work as well: <a href="/en/characters/bublo/">Bublo</a>'s mouth drops open when surprised, and <a href="/en/characters/zumbi/">Zumbi</a>'s eyebrow goes up when there's a plan.</p>
<h2>4. Pause a wordless cartoon</h2>
<p>With no dialogue, children have to work out the story from faces and movement. Pause and ask, "How do they feel now? How can you tell?" The moment Bublo is wrongly accused in <a href="/en/episodes/ep-1-which-one-is-real/">Which One Is Real?</a> is a good place to stop.</p>
<h2>5. Allow the feeling, limit the behavior</h2>
<p>"You can be angry. You can't hit." keeps the two apart. The feeling isn't wrong; what we do with it is what we learn.</p>
<h2>6. Say how you feel, too</h2>
<p>"I'm tired today, so I'm a bit impatient" shows that adults have feelings and can talk about them.</p>
<h2>A short activity to do together</h2>
<p>Print the <a href="/en/coloring-pages/">coloring pages</a> and ask, "Which character are you like today?" Let your child explain the choice while coloring. There is no right answer.</p>
<p class="not">These are general suggestions, not professional advice. If your child's feelings make everyday life hard for a long time, talk to a child development specialist or your doctor.</p>"""),
    },
    "sozsuz": {
        "tr": ("rehber/sozsuz-cizgi-film/",
               "Sözsüz çizgi film nedir? Çocukla izlemek için ipuçları",
               "Sözsüz (konuşmasız) çizgi film nedir, çocukla nasıl izlenir? Bilinen örnekler, izlerken sorulacak sorular ve kısa bölümler.",
               "Sözsüz çizgi film nedir, çocukla nasıl izlenir?",
               """<p class="giris">Sözsüz ya da konuşmasız çizgi film, hikâyeyi diyalog yerine hareket, yüz ifadesi, müzik ve ses efektleriyle anlatan animasyondur. Dil bilmeyi gerektirmez; aynı bölümü Ankara'daki de Londra'daki de izleyip güler.</p>
<h2>Bilinen örnekler</h2>
<p>Tom ve Jerry'nin büyük bölümü, Pembe Panter, Kuzu Shaun, Larva ve Oddbods konuşmaya çok az yer verir ya da hiç vermez. Hepsinde ortak olan şey, şakanın gözle anlaşılmasıdır.</p>
<h2>Neden birlikte izlemek keyifli?</h2>
<ul><li>Hikâyeyi çocuk anlatır. Konuşma olmadığı için "ne oldu?" sorusunun cevabı ondadır.</li><li>Yüzlere bakmak gerekir. Bu, <a href="/rehber/cocuklara-duygular-nasil-anlatilir/">duygular üzerine konuşmak</a> için doğal bir fırsattır.</li><li>Evde farklı diller konuşuluyorsa herkes aynı anda izleyebilir.</li></ul>
<h2>İzlerken sorulabilecek 5 soru</h2>
<ol><li>Sence şimdi ne olacak?</li><li>Yüzüne bak, ne hissediyor?</li><li>Bunu neden yaptı?</li><li>Sen olsan ne yapardın?</li><li>Bu sahnede konuşsalardı ne derlerdi?</li></ol>
<h2>Kısa bir bölümle başlayın</h2>
<p>Damzey Moods bölümleri yaklaşık 30–60 saniye sürer ve tek kelime konuşma içermez. İlk olarak altı karakteri tanıtan <a href="/bolumler/kim-kim/">Kim Kim?</a> videosunu, ardından yılbaşı gecesi geçen <a href="/bolumler/bolum-1-hangisi-gercek/">Hangisi Gerçek?</a> bölümünü izleyebilirsiniz. Hepsi <a href="/bolumler/">bölümler sayfasında</a>.</p>
<p>Ekran süresi ve içerik seçimi aileden aileye değişir. Yeni bir yapımı önce kendiniz izlemek her zaman iyi bir fikirdir.</p>"""),
        "en": ("en/guides/cartoons-without-dialogue/",
               "Cartoons without dialogue for kids: how to watch together",
               "What cartoons without dialogue are, well-known examples, and five questions to ask while watching a no-dialogue cartoon with your child.",
               "Cartoons without dialogue: how to watch them with kids",
               """<p class="giris">A cartoon without dialogue tells its story through movement, facial expressions, music and sound effects instead of speech. No language needed: a child in Ankara and a child in London can laugh at the same episode.</p>
<h2>Well-known examples</h2>
<p>Most of Tom and Jerry, The Pink Panther, Shaun the Sheep, Larva and Oddbods use little or no speech. What they share is a joke you can understand with your eyes.</p>
<h2>Why they're fun to watch together</h2>
<ul><li>Your child becomes the storyteller. With no dialogue, the answer to "What happened?" is theirs.</li><li>You have to look at faces, which makes it easy to <a href="/en/guides/talking-to-kids-about-feelings/">talk about feelings</a>.</li><li>In a home with more than one language, everyone can watch at the same time.</li></ul>
<h2>5 questions to ask while watching</h2>
<ol><li>What do you think happens next?</li><li>Look at that face. How do they feel?</li><li>Why did they do that?</li><li>What would you do?</li><li>If they could talk in this scene, what would they say?</li></ol>
<h2>Start with a short one</h2>
<p>Damzey Moods episodes run about 30 to 60 seconds, with not a single word spoken. Start with <a href="/en/episodes/meet-the-moods/">Meet the Moods</a>, which introduces all six characters, then try the New Year's Eve mystery <a href="/en/episodes/ep-1-which-one-is-real/">Which One Is Real?</a> You'll find them all on the <a href="/en/episodes/">episodes page</a>.</p>
<p>Screen time and content choices differ from family to family. Watching something new yourself first is always a good idea.</p>"""),
    },
    "hakkimizda": {
        "tr": ("hakkimizda/",
               "Damzey Moods hakkında: kimiz, ne yapıyoruz?",
               "Damzey Moods, altı karakterin kısa ve sözsüz çizgi filmlerini üreten bağımsız bir çizgi film ve oyuncak markası. Nasıl çalıştığımızı ve iletişim bilgilerini okuyun.",
               "Damzey Moods hakkında",
               """<p class="giris">Damzey Moods, altı küçük karakterin büyük duygularını anlatan bağımsız bir çizgi film markası. Kısa, sözsüz ve komik bölümler yapıyoruz.</p>
<h2>Bölümler</h2>
<p>Bölümlerde konuşma yok; hikâye yüzlerle, hareketlerle ve seslerle anlatılıyor. Yeni bölümler <a href="https://www.youtube.com/@damzeymoods">YouTube kanalımızda</a> yayınlanıyor ve <a href="/bolumler/">bu sitedeki bölümler sayfasına</a> ekleniyor.</p>
<h2>Oyuncaklar</h2>
<p>Peluş ve mini figürler hazırlık aşamasında. Sitede gördükleriniz tasarım görselleri; satış henüz başlamadı. Başladığında bu sitede ve hesaplarımızda duyuracağız.</p>
<h2>Yapay zekâ kullanımı</h2>
<p>Karakter görselleri ve site metinleri yapay zekâ araçlarının yardımıyla hazırlandı.</p>
<h2>İletişim</h2>
<p>Soru, öneri ve iş birliği için: <a href="mailto:destek@damzey.com">destek@damzey.com</a></p>"""),
        "en": ("en/about/",
               "About Damzey Moods: who we are and what we make",
               "Damzey Moods is an independent cartoon and toy brand making short, wordless episodes about six characters. Read how we work and how to reach us.",
               "About Damzey Moods",
               """<p class="giris">Damzey Moods is an independent cartoon brand about six little characters with big feelings. We make short, funny episodes with no dialogue.</p>
<h2>The episodes</h2>
<p>Nobody speaks. Faces, movement and sound tell the story. New episodes go up on <a href="https://www.youtube.com/@damzeymoods">our YouTube channel</a> and are added to <a href="/en/episodes/">the episodes page</a> here.</p>
<h2>The toys</h2>
<p>Plush toys and mini figures are still in development. What you see on this site are design images, and sales have not started yet. We'll announce it here and on our accounts when they do.</p>
<h2>How we use AI</h2>
<p>Character artwork and website text were prepared with the help of AI tools.</p>
<h2>Contact</h2>
<p>For questions, ideas and partnerships: <a href="mailto:destek@damzey.com">destek@damzey.com</a></p>"""),
    },
    "gizlilik": {
        "tr": ("gizlilik/",
               "Gizlilik: hangi bilgiler işlenir? | Damzey Moods",
               "damzey.com'da üyelik, form, reklam ve ziyaretçi takibi yok. Barındırma, YouTube oynatıcısı ve e-posta sırasında hangi bilgilerin işlendiğini okuyun.",
               "Gizlilik",
               """<p class="giris">Bu sitede üyelik, form, sipariş, reklam ve ziyaretçi takibi yok. Site kendi çerezini kullanmıyor.</p>
<p>Son güncelleme: 27 Aralık 2026</p>
<h2>Siteyi açtığınızda</h2>
<p>Site GitHub Pages üzerinde barındırılıyor. GitHub, güvenlik için ziyaretçilerin IP adresini kaydedebilir. Ayrıntılar <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub gizlilik bildiriminde</a>. Biz bu kayıtlara erişmiyoruz.</p>
<h2>Bölüm izlediğinizde</h2>
<p>Bölümler YouTube'un gelişmiş gizlilik modundaki oynatıcısıyla (youtube-nocookie.com) gösteriliyor. Ana sayfada YouTube'a ancak bir bölüme dokunduğunuzda bağlanılır; bölümün kendi sayfasında oynatıcı sayfayla birlikte yüklenir. Bu sırada YouTube IP adresiniz gibi teknik bilgileri alır ve <a href="https://policies.google.com/privacy?hl=tr">Google gizlilik politikası</a> geçerli olur.</p>
<h2>Bize e-posta yazdığınızda</h2>
<p>E-posta adresinizi ve yazdıklarınızı yalnızca size yanıt vermek için kullanırız. E-postalar Cloudflare üzerinden Gmail hesabımıza ulaşır; bu hizmetlerin sunucuları yurt dışında olabilir. Yazışmanızı silmemizi istediğinizde sileriz.</p>
<h2>Çocuklar</h2>
<p>Sitede çocuklardan bilgi istemiyoruz. Bize yazmak isteyen çocuklar bunu lütfen bir yetişkinle birlikte yapsın.</p>
<h2>Haklarınız</h2>
<p>Hakkınızda bilgi tutup tutmadığımızı sorabilir, düzeltilmesini veya silinmesini isteyebilirsiniz: <a href="mailto:destek@damzey.com">destek@damzey.com</a>. Türkiye'deki haklarınız 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun 11. maddesinde yazıyor.</p>
<h2>Değişiklikler</h2>
<p>Oyuncak satışı başlarsa sipariş ve ödeme bilgileri için bu sayfayı önceden güncelleyeceğiz.</p>"""),
        "en": ("en/privacy/",
               "Privacy: what information is processed? | Damzey Moods",
               "damzey.com has no accounts, forms, ads or visitor tracking. Read what is processed by our hosting, the YouTube player and email.",
               "Privacy",
               """<p class="giris">This site has no accounts, forms, orders, ads or visitor tracking. It sets no cookies of its own.</p>
<p>Last updated: December 27, 2026</p>
<h2>When you open the site</h2>
<p>The site is hosted on GitHub Pages. GitHub may log visitors' IP addresses for security. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub privacy statement</a>. We have no access to those logs.</p>
<h2>When you watch an episode</h2>
<p>Episodes play in YouTube's privacy-enhanced player (youtube-nocookie.com). On the home page, nothing is loaded from YouTube until you tap an episode; on an episode's own page the player loads with the page. YouTube then receives technical information such as your IP address, and the <a href="https://policies.google.com/privacy?hl=en">Google privacy policy</a> applies.</p>
<h2>When you email us</h2>
<p>We use your email address and message only to reply to you. Email reaches our Gmail account through Cloudflare, and these services may use servers in other countries. We delete our correspondence when you ask us to.</p>
<h2>Children</h2>
<p>We don't ask children for information on this site. Children who want to write to us should please do it together with an adult.</p>
<h2>Your rights</h2>
<p>You can ask whether we hold information about you, and ask us to correct or delete it: <a href="mailto:destek@damzey.com">destek@damzey.com</a>.</p>
<h2>Changes</h2>
<p>If toy sales begin, we will update this page beforehand to cover order and payment information.</p>"""),
    },
}

BOYAMA = {
    "tr": ("Çizgi film karakterleri boyama sayfaları (ücretsiz PDF)",
           "Altı Damzey Moods karakteri için ücretsiz, yazdırılabilir boyama sayfaları: Bublo, Zumbi, Yuppi, Dozi, Fasu ve Sorbi. A4 PDF, üyelik gerekmez.",
           "Çizgi film karakterleri boyama sayfaları",
           "Altı Damzey Moods karakterinin boyama sayfaları ücretsiz. A4 boyutunda, kalın çizgili ve yazdırmaya hazır; üyelik gerekmez.",
           "Altı sayfayı indir (PDF)", "Boyarken oynanacak 3 küçük oyun",
           ["<b>Bugün hangisi gibisin?</b> Çocuk o günkü haline en yakın karakteri seçip boyasın ve nedenini anlatsın.", "<b>Renkleri karıştır.</b> Dozi turuncu, Zumbi mor olsa huyları da değişir miydi?", "<b>Yanına çiz.</b> Karakterin çevresine onu mutlu edecek üç şey ekleyin."],
           "Evde, sınıfta ve kütüphanede serbestçe yazdırıp çoğaltabilirsiniz. Satmak ve başka bir üründe kullanmak için lütfen bize yazın."),
    "en": ("Free cartoon character coloring pages (printable PDF)",
           "Free printable coloring pages of the six Damzey Moods characters: Bublo, Zumbi, Yuppi, Dozi, Fasu and Sorbi. A4 PDF, no sign-up.",
           "Free cartoon character coloring pages",
           "Coloring pages for all six Damzey Moods characters, free to print. A4 size with bold outlines, and no sign-up.",
           "Download all six pages (PDF)", "3 little games to play while coloring",
           ["<b>Which one are you today?</b> Let your child pick the character closest to today's mood, color it and explain why.", "<b>Mix up the colors.</b> If Dozi were orange and Zumbi purple, would they act differently?", "<b>Draw around it.</b> Add three things that would make the character happy."],
           "Print and copy them freely at home, in class and at the library. To sell them or use them in another product, please write to us."),
}
