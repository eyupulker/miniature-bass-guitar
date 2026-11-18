# Yapım kılavuzu · solak şeker elma mini bas

Bu dosya her işin adım kartı. Kart düzeni hep aynı:
**Alet** · **Yap** · **Bitti, eğer** · **Fazla gittin, eğer** · **Süre / bekleme**.

Parça adları kesim dosyalarındakiyle aynı (`cut/RAPOR.md`, `cut/*.png`). Ölçüler mm.
Lazerdeki işaretlerin anlamı:

| İşaret | Anlamı |
|---|---|
| 🔵 mavi çizgi | **durma çizgisi**: zımparala ya da törpüle, çizgiye gelince dur |
| 🔵 tarama | **kaldır**: tarama kaybolana kadar ahşap al |
| 🔵 daire içinde sayı | **bölge**: o bölgenin kartını aç |
| 🔵 orta çizgi (sap arkası) | **dokunma**: sapın en derin noktası, bu çizgi kalmalı |

---

## Takvim

| Gün | Nerede | İş |
|---|---|---|
| **Per 22 Eki** | ev | Notu oku, kararları onayla. DORE'yi ara (tel stoğu). Annenle atölye günlerini konuş: **Cumartesi uzun gün** lazım. |
| **Cum 23** | dükkânlar, ev | Alışveriş. Evde ölç, `olcumler.toml`'a yaz (ya da bana yaz), dosyalar yeniden üretilir. |
| **Cmt 24** | annende, uzun gün | Sabah lazer ayarı (önce 15 ya da 16 numaralı plakada) ve deneme kesimleri. Öğleden sonra levha 2. 🆕 Burgular ölçüldü (25 Ekim): levha 1'den önce deneme kartında burgu denemesi (kart 24-2, madde 8). Deneme sap ve mini gövde yapıştırılır. Çubuklar levha 1 kesilince epoksiye. |
| **Paz 25** | | 🆕 Levha 1 kesildiyse sabah gövde katmanları yapıştırılır (çubuklar bir gece önce epoksilenmiş olmalı); değilse bir gün kayar. Klavye boyanır. Perde telleri kesilir. Akşam perdeler düzletilip klavyeye bastırılır, kumpasla ölçülür. Mini gövdede yuvarlatma denemesi. |
| **Pzt 26** | akşam | Gövde işkenceden çıkar, düzlük kontrolü. Klavye yapıştırılır (kavela pimleri + takozlar). Mini gövdeye dolgu astarı. |
| **Sal 27** | akşam | 🆕 Perde düzleme (kart 27-P, 1,5–2 saat), sonra kafa arkası plakası (kart 27-K) ve bölge 3 (topuk). Mini gövdeye gümüş ve kırmızı denemesi. |
| **Çar 28** | arife, öğleden sonra | 🆕 Bölge 2 (sap arkası, plaka kuruyunca). Bölge 1 + 4, perde uçları, 180 → 240 zımpara. Resim alanları ve isim yeri mühürlenir, maskelenir. Dolgu astarı 1–2. **KARAR NOKTASI** (aşağıda). |
| **Per 29** | | Doğum günü. Atölye yok. |
| **Cum 30** | akşam, sıcak oda | Astar 320 zımpara. Gümüş, şeker kırmızısı katları, vernik. |
| **Cmt 31** | | Sabah son vernik (kutu izin veriyorsa). Öğleden sonra maskeler, yağ, montaj, köprü ayarı, teller. Gün boyu akort. |
| **Paz 1 Kas** | | Gece testi, son akort, paketleme. |

**Karar noktası, Çarşamba gecesi:** bölge 1–4 bitmediyse şeker elma boyayı bırak, **yedek boya planına** geç (kart 28-Y). Yedek plan bir günde biter.

🆕 **25 Ekim:** Kesim kaydı, gün başlıkları ilk takvime göre duruyor; kartları sırayla izle. 1 Kasım artık esnek bir hedef: bir kart bitmeden sonrakine geçme.

🆕 **18 Kasım:** Takvim ilk plandaki haliyle duruyor. Neyin gerçekte ne zaman yapıldığı `docs/GUNLUK.md`'de, sıradaki iş `README.md`'nin **Durum** bölümünde. Son yapılan: 17 Kasım akşamı klavye sapa yapıştırıldı (kart 26-2). Sıradaki: perde uçları (kart 26-U), sonra perde düzleme (kart 27-P).

---

## Perşembe 22 Ekim

### Kart 22-1 · Hazırlık
**Yap**

1. `docs/arsiv/GECE-NOTU-22-EKIM.md` ve bu dosyayı oku; değişen kararları onayla ya da bana yaz.
2. DORE'yi ara (0850 955 77 77): Kala Road Toad Pahoehoe U-Bass tel seti stokta mı? Cuma ayırtsınlar.
3. Annenle konuş: Cumartesi bütün gün lazer lazım; Pazar, Pazartesi, Salı akşamları ve Çarşamba öğleden sonra kısa çalışma.
4. Atölyeye sor: lazer hangi programla çalışıyor (RDWorks mi, LightBurn mi)? SVG ya da DXF açabiliyor mu? Bir USB bellek hazırla.
5. İsim: kafadaki isme karar verince `olcumler.toml` içindeki `isim = ""` satırına yaz (ya da bana söyle). **Çarşamba sabahına kadar** yeter: hizalama artıları A'ya her durumda kazınıyor, isim şablonu Çarşamba atölyede küçük bir kesimle çıkar.

**Bitti, eğer** tel ayrıldı, Cumartesi günü kesin, programın adı biliniyor.

---

## Cuma 23 Ekim

### Kart 23-1 · Alışveriş
**Alet** `docs/alisveris-listesi.md`, kumpas (ilk iş onu al).
**Yap**

1. Listedeki sırayla git. Kontrplağı dükkânda 3 yerden ölç; **en ince değeri** not al.
2. Çubuğu kontrplaktan **sonra** al: kontrplak ≥ 6,1 mm ise 6 mm çubuk, değilse 5 mm.
3. Burguları telle dene (listedeki kontrol listesi), en hafifini al.
4. Yedek boya planı için hobi dükkânından bir kutu **şeffaf kırmızı su bazlı renkli vernik** al (~150 TL). Kullanmazsan dursun.

### Kart 23-2 · Evde ölçüm
**Alet** kumpas, mutfak tartısı.
**Yap**

1. Listenin sonundaki "Eve gelince ölç ve yaz" maddelerini ölç.
2. `olcumler.toml`'a yaz, ölçtüğün bölümde `olculdu = true` yap. Ya da sayıları bana yaz, ben girerim.
3. Dosyaları üret: `.venv/bin/python tools/cutfiles.py`. Çıktıdaki **kontroller** satırı "0 sorun" demeli. (Ölçmeden önce 1 sorun görünür: çubuk ile kontrplak kalınlığı. Ölçünce düzelir.)
4. `cut/onizleme-montaj.png`'yi aç: başlıkta **SOLAK · bas tarafı altta** yazmalı, uzun boynuz altta olmalı.
5. `cut/` klasörünü USB belleğe kopyala. Dizüstünü de Cumartesi atölyeye götür; deneme sonrası sayılar değişecek.

**Bitti, eğer** rapordaki "Tahmini değerler" listesinde sadece `lazer_kontrplak` ve `lazer_pleksi` kaldı. Onlar Cumartesi deneme kartından gelecek.

---

## Cumartesi 24 Ekim · annende, uzun gün

> **Güvenlik:** lazer çalışırken başından ayrılma. Hava üfleme ve egzoz açık. Pişirme kâğıdı ve bant alev alabilir.

### Kart 24-1 · Lazer ayarı ve dosyayı içeri alma
**Yap**

1. Dosyayı aç (SVG ya da DXF, aynı şey). Ölçek **1:1, mm**.
2. Renkler katman olur, sıraları:
   - 🔵 **mavi** (#0000FF): kazıma, 🆕 **çizgi modu** (LightBurn'de *Line*, RDWorks'te *Cut*), düşük güç, kesmeden. **İlk.**
   - 🟣 **mor** (#FF00FF): iç kesimler (delik, yuva, kanal). **İkinci.**
   - 🔴 **kırmızı** (#FF0000): dış kesim. **En son.** (Parça düşmeden önce delikleri kesilmiş olmalı.)

   > 🆕 **Mavi katmanı asla *Fill* ya da *Scan* (doldurma/tarama) moduna alma.** Kapalı mavi çizgilerin (gövdenin durma çizgisi, resim alanı çerçeveleri, daireler) içi dolu yakılır: A'nın ön yüzü ve resim alanları gider. Ayarları atölyedeki kişi yapıyorsa bunu ona özellikle söyle.
3. Her dosya bir **levha** ölçüsünde çizildi (kontrplak 760 × 760, alınan plakaların ölçüsü; pleksi 500 × 350). Her dosyanın **sol üst ve sağ alt köşesinde küçük bir artı** var (levha çerçevesi). 🆕 Deneme dosyası ayrı bir yedek plakada kesiliyor (kart 24-2), bu yüzden dosyalar arasında başlangıç noktası tutturmak gerekmiyor. Kesmeden önce lazerin çerçeve (*frame*) tuşuyla kesimin plakanın neresine düşeceğine bak. Kontrplağın damarı **yatay** olsun (plakadaki damar oku makinenin uzun ekseni boyunca).
4. İçeri alınca deneme kartını kumpasla kontrol et: **175 × 110 mm** olmalı. Değilse ölçek yanlış, kesme.
5. 🆕 Program DXF'i açmazsa SVG'yi dene; o da açılmazsa `cut/r12/` içindeki eski biçim (R12) DXF'i.
6. 🆕 **Plakayı tablaya düz bastır.** Kesim yolunun dışında kalan köşelere ağırlık koy. Eğik plakada odak kayar, kesim yer yer yarım kalır.
7. 🆕 **Kesim bitince plakayı oynatma.** Önce parçaların düştüğüne bak (parmakla hafifçe bastır). Düşmeyen varsa aynı başlangıç noktasıyla kırmızı katmanı bir kez daha çalıştır.

### Kart 24-2 · Deneme kesimleri
**Alet** kumpas, perde teli artığı, kavela, çubuk, deneme eşiği, 3,5 × 16 vida, teller.
**Yap**

🆕 **Önce:** plakaları metreyle ölç, iki kenarı da. Levha 1'de parçalar damar yönünde 748 mm'ye uzanıyor: plaka 750 mm'den kısaysa kesme, bana yaz. Levha 1 ve levha 2 için plakaları seç (levha 1'e en düzü), numaralarını `olcumler.toml`'da `levha1` ve `levha2`'ye yaz.

1. `00-deneme-kontrplak`: 🆕 **ayrı bir yedek plakada** kes, levha 2'nin plakasında değil. 15 ya da 16'yı da kullanma (kalınlıkları düzensiz); kalınlığı 5,8 civarında olan bir plaka seç. Parçalar plakanın sağ üst köşesine düşüyor. İçinde deneme kartı, 2 burgu şeridi, 5 kat mini gövde ve 3 parça deneme sap var.
2. `00-deneme-pleksi`: pleksinin sağ alt köşesine düşüyor. Deneme pleksi kartı ve deneme eşiği. 🆕 **Pleksi henüz gelmediyse bu maddeyi ve madde 9'u atla;** pleksi gelince bir akşam, `20-pleksi`'den hemen önce yap.
3. **Kazıma ayarı:** karttaki çizgi, tarama, "2" dairesi ve 3 boy "Aa1" yazısına bak. Çizgiler net görünsün. 🆕 Derinlik yok denecek kadar az olsun: tırnağa takılmayan kahverengi bir iz (~0,05–0,1 mm). Sapın ve kafanın arkasındaki çizgiler sonunda zımparayla silinecek, boyanın altındakiler astarla kapanacak. Gerekirse güç/hızı değiştirip tekrar kazı. Pleksideki kazıma beyaz buzlu görünmeli.
4. **Kerf:** karttan düşen **20 mm kare parçayı** (deliği değil) ölç. Ölçtüğün sayı `kare` olur, kerf = 20 − kare. Pleksi karesi için de aynısı. 🆕 Deliği ölçersen kerf eksi çıkar; dosya üretici bunu yakalar ve durur.
5. **Perde yuvası** ("PERDE", 5 yuva): perde teli artığını her yuvaya bastırarak dene. 🆕 Kartın **üst** yüzünden dene (lazerde yukarıda kalan yüz): yuva V şeklinde, üstte geniş. Klavyede de perdeler üst yüzden takılacak (kart 24-3). 🆕 Taç yüksekliği de burada ölçülür; ikisi de `perde-olcum.html`'de, 4. ve 5. madde. 🆕 Doğru yuva: perde **hafif baskıyla** (parmak ya da işkence) yerine giriyor, ters çevirince düşmüyor, tokmakla zorlamak gerekmiyor, yuvanın ucunda çatlak yok. **Kama gibi sıkı olanı seçme:** yuvalar klavyeyi boydan boya kesiyor, 21 sıkı perde gevşek klavyeyi uzatıp eğebilir. Hafif bol kalan perdeyi japon yapıştırıcısı tutar. Altındaki sayıyı al.
6. **Kavela** ("KAVELA", 5 delik): elle ya da hafif tokmakla girip sıkı duran delik. 🆕 Kavela elinde değilse levhaları kesmeden önce al: pimler ve klavye noktaları bütün katmanlarda bu ölçüyle kesiliyor. Hiç alınamazsa `kavela_deligi = 5.80` kalsın (bitmiş delik 6,0); kalın gelen kavelayı zımparayla incelt.
7. **Çubuk** ("ÇUBUK", 5 kanal): çubuğun hafif zorla girdiği kanal. Bol olursa epoksi doldurur, sıkıyı seç.
8. 🆕 **Burgu** (kontrplak kartında "BURGU", 3 delik, ve 2 burgu şeridi):
   - Bir burgunun boynunu deliklere arkadan dene. Elle sıkıca girip oynamayan delik → `[burgu]` altına `burc_deligi = <altındaki sayı>`.
   - 🆕 Kumpasla üç ölçü daha: **pulun kalınlığı**, **altıgenin yüksekliği** ve milin tepesindeki **yarığın derinliği**. `[burgu]` altında `pul_kalinligi`, `altigen_yuksekligi`, `yarik_derinligi` satırlarına yaz. Levhaları değiştirmiyor; milde sargı yerini ve sıfır perdedeki açıyı bunlar belirliyor.
   - **3 kat denemesi:** kartı ve iki şeridi, delikler üst üste gelecek şekilde diz. Bu, burgu yerindeki kafa kadar kalın (17,5 mm). Burguyu arkadan sok, önden pulu ve burcu tak, elle sonuna kadar vidala. Burç dibe oturmadan katları sıkıştırmalı, burgu oynamamalı.
   - Bir şeridi çıkar (2 kat): burç dibe oturur, burgu oynar. Kafaya üçüncü katın gelme sebebi bu.
   - 3 katta burgu oynuyorsa levha 1'i kesme, bana yaz.
9. **Pleksi kartı:**
   - Deneme eşiği oynamadan oturuyor → `esik_yuvasi`.
   - 3,5 vida rahat geçiyor → `vida_deligi`.
   - Her tel için 3 tarak yuvasından teli sıkmadan tutanın payı (0,0 / 0,2 / 0,4) → `tel_payi`.
10. Seçtiğin sayıları `olcumler.toml`'a yaz (`lazer_kontrplak` ve `lazer_pleksi`), `olculdu = true` yap, dosyaları yeniden üret. Kontroller "0 sorun" demeli.

**Bitti, eğer** rapordaki "Tahmini değerler" listesi boş.
**Fazla gittin, eğer** iki yuva arasında kaldın: perde için tokmaksız giren en sıkıyı, kavela için sıkı olanı, çubuk için bol olanı seç.
**Süre** kesim + ölçüm ~1,5 saat.

### Kart 24-3 · Bütün kesimler
**Yap**

1. `10-kontrplak-1`: A, B, 3, klavye, takoz1, takoz2, 🆕 kafa-arkası, 🆕 2 yuva-dolgusu (37 × 2,9 mm'lik iki küçük şerit; kart 25-4 ve 26-2'de tarak yuvasına konuyor, kaybetme). **Burgu denemesinden (kart 24-2, madde 8) sonra kes;** `burc_deligi`'ni yazdıysan önce dosyaları yeniden üret, kafadaki delikler o ölçüyle çıksın.
   - 🆕 **Klavye lazerden çıkar çıkmaz üst yüzüne kurşun kalemle bir ok çiz** (sıfır perdeye doğru). Klavyede kazıma yok, iki yüzü aynı görünüyor; perdeler deneme kartındaki gibi üst yüzden takılacak.
2. `11-kontrplak-2`: 1, 2, köprü-şablonu, kavela-şablonu (3 kat), zımpara takozları, 🆕 mastarlar (N3/N7/N12, R6/R3, perde-terazisi-60/30), jak-kılavuzu (5 parça, SONRA; 🆕 üzerlerinde "JAK 1" … "JAK 4" yazıyor, yazılı yüz yukarı bakar), düğme-deliği-kılavuzu (SONRA), 🆕 ses düğmesi başlığı düğme-1/2/3 (2 takım, SONRA), 🆕 perde-pres-takozu (3 parça). 🆕 Deneme ayrı plakada kesildiği için levha 2'deki boş köşe kullanılmıyor.
3. `20-pleksi`: köprü-taban, 5 çift köprü-K/T, 5 eşik, tarak, tarak-yedek, 2 manyetik-kapağı, arka-kapak. 🆕 Pleksi annende yok, satın alınıyor. Bu parçalar ancak Cumartesi 31'deki montajda lazım: pleksi gelince hafta içi bir akşam (ya da Cuma) kes. Mastarlar artık kontrplakta.
4. `30-maske`: krep bandı pişirme kâğıdına **5 mm üst üste bindirerek şerit şerit** yapıştır (bant 50 mm, maskeler daha geniş), sonra kes. 🆕 Levha 30 × 27 cm. Maske-A, maske-B, maske-deneme, harf-deneme (ve isim yazdıysan isim-şablonu), 🆕 perde-arası-maskeler (21 şerit, Salı perde düzlemede lazım; pişirme kâğıdının üstünde dursunlar).
5. Her parçayı kesildiği gibi etiketle (kurşun kalemle, yapışacak yüze).

**Bitti, eğer**

- Bütün parçalar tek parça çıktı.
- A, B, 1, 2 ve 3 aynı üç pime üst üste oturuyor (kuru deneme).
- Kuru denemede A'nın kazıma yüzü yukarıda, B'nin ve 1'in kazıma yüzü aşağıda (gitarın arkası).

**Fazla gittin, eğer** bir katman pimlere oturmuyor: ters çevrilmiş. Pimler bilerek simetrik değil, ters katman oturmaz. Çevir.

> **Yüzler:**
> - A, 2, 3: kazıma yüzü **öne** bakar.
> - B ve 1: kazıma yüzü **arkaya** bakar (sap arkasındaki tarama, arka yüzdeki çizgiler).
> - 🆕 Kafa-arkası: kazıma yüzü **arkaya** bakar (taralı rampa, yuvarlatma çizgisi). "KAFA ARKA" yazısı ve "2" dairesi rampanın üstünde: rampa oyulunca giderler.
> - B'nin üstündeki "B ARKA" yazısı ile 2 ve 3'teki "ÖN YÜZ" yazıları yapıştırınca görünmez kalır. 🆕 1. kattaki "1 ARKA" yazısı ile "1" dairesi arka kapağın altında kalır; sap arkasındaki "2" daireleri taramanın içinde, oyulunca gider.

### Kart 24-4 · Sap çubukları (epoksi)
**Alet** demir testeresi, eğe, 120 zımpara, izopropil alkol, epoksi, eldiven, karton parçası, düz tahta.
**Yap**

1. Çubuktan **2 × 345 mm** kes (rapordaki değer; ölçümle biraz değişebilir). Uçları eğeyle düzelt.
2. Çubukları 120 zımparayla pürüzlendir, alkolle sil, kurusun.
3. A'yı düz tahtanın üstüne koy, kanalların altına pişirme kâğıdı ser.
4. Epoksiyi karıştır, kanala ve çubuğa sür, çubuğu bastır. Çubuk A'nın **iki yüzünden de dışarı taşmasın**. Cetveli kanal boyunca koy, çubuğa değiyor ama cetvel kalkmıyorsa doğru.
5. 30–60 dakika sonra (epoksi lastik gibiyken) taşanı her iki yüzden karton ya da keski ile kazı. A düz kalmalı, yoksa yapıştırmada boşluk kalır.

**Bitti, eğer** çubuk iki yüzde de yüzeyle aynı hizada, kanal kenarında epoksi tümseği yok.
**Fazla gittin, eğer** çubuk yüzeyden taşıyor: ertesi sabah metal eğe ve 120 zımparayla aynı hizaya indir.
**Süre / bekleme** 30 dk iş. Yavaş epoksi **bir gece** kürlensin.

### Kart 24-5 · Deneme sap ve mini gövde yapıştırma
**Alet** tutkal, kavela + kavela-şablonu, işkence.
**Yap**

1. **Deneme sap:** deneme-sap-A + deneme-sap-B (taramalı yüz dışarıda, alta) + deneme-sap-klavye. 🆕 İki noktaya (3. ve 5. perde) 12 mm kavela tak (kart 25-3), tutkalla, işkencele. İstersen çubuk artığından 2 × 78 mm parçayı A'nın kanallarına epoksiyle koy.
2. **Mini gövde:** 5 kat, 2 pim (29 mm kavela).
   - Mini-gövde-1'in kazıma yüzü **aşağıda**.
   - Mini-gövde-5'in (elipsli) kazıma yüzü **yukarıda**.

   Tutkalla, işkencele.

   🆕 **Kronometreyle yap:** 4 tutkal yüzeyini sürüp katları pimlere dizmek ve işkenceye almak kaç dakika sürdü, not et. Gerçek gövdede tutkal yüzeyi ~10 kat büyük, tutkalın açık süresi ise 5–15 dakika. 3 dakikayı geçtiyse kart 25-1'den önce bana yaz: gövdeyi iki aşamada yapıştırırız ya da bir yardımcı ve rulo kullanırsın.
3. 🆕 **Perde pres takozu:** 3 parçayı tutkalla üst üste yapıştır, kenarlarını hizala, düz tahtanın üstünde işkenceye al. Yarın akşam perdelerde lazım (kart 25-4).

**Süre / bekleme** 20 dk. Bir gece işkencede.

---

## Pazar 25 Ekim

### Kart 25-1 · Gövde katmanlarını yapıştırma
**Alet**

- Tutkal ve karton (sürmek için).
- 3 adet 29 mm kavela pimi.
- 6 işkence, 2 kalın düz tahta.
- **Sap tahtası: 45–50 cm uzun, düz, ~18 mm kalın, 🆕 en fazla 4 cm geniş.** Topukta boynuzların arasına girmeli: bas tarafındaki boynuzun iç kenarı sapın ortasından 22,7 mm uzakta. Bu tahta kart 26-2 ve 27-P'de de kullanılıyor; kafa arkası plakası ancak kart 27-K'de yapıştırılacağı için kafanın altına kadar uzanır.
- Alüminyum cetvel, nemli bez.

**Yap**

1. **Önce kuru dene** (tutkalsız), sırayı ezberle. Alttan üste:
   - 1: kazıma yüzü aşağı, masaya
   - 2: "2 ÖN YÜZ" yukarı
   - 3: "3 ÖN YÜZ" yukarı
   - B: taramalı yüz aşağı
   - A: kazıma yüzü yukarı, çubuklar içinde
2. Pimleri 1. katın altından hizala. Üstte 1 mm içeride kalırlar, köprü ve kapak örter.
3. Sap kısmı sadece A+B; gövdenin alt üç katı (1, 2, 3) kadar yukarıda havada kalır. **Sapın altına düz tahtayı koy.** 🆕 Tahta 1+2+3 katlarıyla **aynı yükseklikte** olmalı: tahtayı ve üç katı üst üste kumpasla ölç. Bizim kontrplak ~5,85 mm, üç kat ~17,5 mm; 18 mm'lik tahta ~0,5 mm **yüksek** kalır. Fark kadar kartonu (iki üç kat kâğıt) **gövdenin altına** koy, tahtanın üstüne değil. Tahta daha inceyse tersi: kartonu tahtanın üstüne koy.
4. Tutkalı ince ve her yere sür. Boşluk ve cep kenarlarına 5 mm kala dur, taşan tutkal içeri akmasın.
5. Katmanları pimlere sırayla indir. Gövdeye üstte ve altta kalın tahta koy, 4 işkenceyle sık. Sapı 2 işkenceyle düz tahtaya bastır (araya ince tahta koy, iz kalmasın). 🆕 İşkencelerden biri kafada olsun: A ile B kafada da birbirine yapışıyor.
6. Sıkılıyken alüminyum cetveli sapın üstüne (A'nın yüzüne) boylu boyunca koy, ışığa tut.
7. Taşan tutkalı nemli bezle sil, özellikle elektronik boşluğunun ve arka açıklığın içinden.

**Bitti, eğer**

- Kenarlarda katman kayması yok (en fazla 0,5 mm).
- Cetvelle sap arasında ışık yok ya da aynı inceliğe sahip bir ışık var.

**Fazla gittin, eğer** sapta ortası çukur ya da tümsek görünüyor. Tutkal donmadan sapın altındaki tahtanın yerini değiştir, işkenceyi çukur noktanın tam üstüne al.
**Süre / bekleme** 30 dk iş. **Pazartesi akşamına kadar** işkencede.

### Kart 25-2 · Klavyeyi boyama
**Alet** su bazlı venge/abanoz ahşap boyası, bez ya da fırça, 320 zımpara, eldiven.
**Yap**

1. Klavyeyi (gevşek, perdesiz) 240 ile hafifçe zımparala, tozunu al.
2. Üstüne ve iki uzun kenarına ince bir kat boya sür, 1 dk sonra fazlasını bezle al. Alt yüzü boyama (tutkal tutmaz).
3. 1 saat kurusun. Su lifleri kabartır: 320 ile **çok hafif** geç, tozunu al. Gerekirse 2. kat.

**Bitti, eğer** renk eşit, kenarlar da koyu, yüzey pürüzsüz.
**Fazla gittin, eğer** zımpara açık renkli kontrplağı çıkardı: o noktaya fırçayla bir damla boya.
**Süre / bekleme** 2 × 1 saat kuruma.

### Kart 25-3 · Kavelaları kesme
**Alet** kavela-şablonu (3 parça), demir testeresi, 6 mm kavela.
**Yap**

1. Şablonu kur, alttan üste: **alt** (dolu, "TABAN") → **orta** (2 delikli) → **üst** (4 delikli).
   - Böylece soldaki 2 delik 2 kat derin olur (12 mm).
   - Sağdaki 2 delik 1 kat derin olur (6 mm).
2. Kavelayı deliğe dibine kadar it, şablonun üst yüzüne yatırdığın testereyle kes.
3. Kes:
   - **6 × 12 mm**: 3, 5, 7, 9, 15, 17. perde noktaları. Klavyeden A'ya geçer, hizalama pimi olur. (19. perdede nokta yok: perde yuvalarına çok yakın düşüyordu.)
   - **8 × 6 mm** (sağdaki 1 kat derin delikler): 2'si 12. perdenin çift noktası, sadece klavyede. 🆕 6'sı perde basarken nokta deliklerine konan geçici destek (kart 25-4); sonra kutuda dursun.
   - **3 × 29 mm**: gövde pimleri (şablonsuz, kumpasla işaretle). Kart 25-1 için bunları sabah kes.

**Bitti, eğer** 12 mm'lik parça klavye + A deliğinde dibe oturunca üst yüzü klavyeyle aynı hizada.

### Kart 25-4 · Perde tellerini kesme, düzletme ve klavyeye bastırma
**Alet**

- Perde teli, tepe keski, plastik tokmak.
- 🆕 Alüminyum cetvel, bez ya da eldiven (perdenin dişi tırtıllı ve keskin).
- İnce metal eğe, japon yapıştırıcısı (ince).
- 🆕 perde-pres-takozu (Cumartesi akşamı yapıştırıldı), 1 işkence, düz tahta, iki şerit pişirme kâğıdı (klavyenin altına ve üstüne).
- 🆕 Bir yuva-dolgusu (levha 1) ve 6 geçici 6 mm kavela parçası (kart 25-3).
- 🆕 Kumpas ve aşağıdaki ölçüm tablosu (çıktısını al ya da deftere çiz).
- `cut/RAPOR.md` içindeki **perde boyları** tablosu.

> 🆕 **Neden bu kadar dikkat:** perde yuvaları klavyeyi boydan boya kesiyor. Perdenin yüksekliğini yuvanın derinliği değil, tacın klavyenin yüzüne oturması belirliyor. Fender perdeleri **kavisli** gelir (9,5"), bizim klavye **düz**. Kavisli bir perde tam oturmazsa ortası 0,75–1,3 mm yukarıda kalır: tam tellerin geçtiği yer. 2, 4, 5 ve 7. adımlar bunu önlüyor.

**Yap**

1. Tabloda her perdenin tel boyu var: 0. perde (sıfır perde) 38,0 mm'den 20. perde 49,6 mm'ye. Perde **yuvanın boyu kadar** kesilir. Yuva klavye kenarına 3 mm kala bitiyor, perde de orada biter. Diş kesme (tırnak budama) yok.
2. 🆕 **Elle düzlet (kesmeden önce, 72 mm'lik parçanın tamamını):** parçayı taç yukarı tut; köprü gibi kavisli, ortası kabarık. Elini bezle sar. İki işaret parmağın iki ucun altında, iki başparmağın tacın ortasının üstünde: kalem kırar gibi yavaşça bastır. Sonra taç aşağı alüminyum cetvelin üstüne koy, ortasını parmağınla tut (bastırma). A4 kâğıdı iki kez katla (4 kat, ~0,4 mm), iki ucun altına itmeye çalış:
   - Kâğıt giriyor: hâlâ kavisli, biraz daha bük. (Fabrikadan ~2,7 mm kavisli gelir.)
   - Kâğıt girmiyor: bitti. Işık geçmeyecek kadar düz olması gerekmiyor: 72 mm'de kalan 0,4 mm, kestiğin perdede 0,2 mm'nin altına iner; pres takozu ortayı bastırır, tırtıllar tutar.
   - Uçlar cetvele değiyor, ortası havada: fazla büktün (ters kavis). İstenmeyen tek durum bu, çünkü takılınca uçlar kalkar. Ters çevir, hafifçe geri bük.
   İşkenceyle düz bastırmak yetmeyebilir: metal düzden öteye bükülmediği için yaylanıp kavisine geri döner. Pense kullanma, taçta iz bırakır. İlk denemeyi 3 yedek parçadan biriyle yap.
3. Teli yuvanın üstüne **ortalayarak** koy (parçanın en düz yeri ortası), iki ucunu işaretle, tepe keskiyle kes. Uçları eğeyle düzelt, tam yuva boyunda olsun.
4. 🆕 **Tek seferde bastır:** klavye düz tahtanın üstünde, boyalı yüz (kalemle ok çizdiğin üst yüz) yukarıda. 🆕 Klavyenin **altına** bir şerit pişirme kâğıdı ser: japon yapıştırıcısı boydan boya açık yuvadan aşağı akarsa klavye tahtaya yapışmasın. Nokta deliklerine **1 kat boyundaki** (6 mm) geçici kavela parçalarını, tarak yuvasına **yuva-dolgusunu** **tutkalsız** tak. İkisi de klavyeyle aynı hizada kalır, perdelerin yanındaki ince duvarları içeriden destekler ve pres takozuna çarpmaz. 🆕 12 mm'lik kavelaları ya da tarağı burada kullanma: klavyeden 4–6 mm taşarlar, pres takozu onlara biner, perdeye basamaz. Perdeyi yuvaya elle yerleştir. Üstüne bir şerit pişirme kâğıdı, onun üstüne pres takozunu koy: takoz perdenin **tamamını** örtsün, ortası perdenin ortasında olsun. İşkenceyle sık; perde boydan boya aynı anda oturur. Klavye gevşekken yuvaların arasında sadece 3 mm kenar şeridi var: tokmağı sadece hafif vuruşlar için kullan, sert vurursan şerit çatlar.
5. 🆕 **Japon yapıştırıcısını şimdi sürme (17 Kasım'da denendi, olmadı).** Perde tırtıllarıyla yuvada durur; yapıştırıcı sadece sigorta. Tacın yanına sürülen yapıştırıcı tacın altına çekilmedi: taç sıkı oturuyor, elimizdeki yapıştırıcı orta kıvamda. Klavyenin altından sürmek de olmadı: diş yuvanın sadece ~1,5 mm'sine giriyor, altındaki ~4 mm boş yuvanın duvarları yapıştırıcıyı emiyor. Yapıştırıcı uçlar eğelendikten sonra, sadece perde uçlarına, iğne ucuyla sürülür (kart 26-U). Pamuklu eldiven giyme: japon yapıştırıcısı pamukla ısınır.
6. 21 perdenin hepsini tak (0'dan 20'ye). Her biri bitince yandan ışığa bak: tacın altında hiçbir yerde ışık yok.
7. 🆕 **Ölç:** klavye hâlâ gevşekken, sıfır perde senden uzakta dursun. Her perdede 3 noktada kumpasın dış çeneleriyle **perdenin tepesinden klavyenin altına** toplam kalınlığı ölç ve tabloya yaz: sol uç ve sağ uç (perde ucundan ~3 mm içeride) ve orta. Bu ölçü hem perdenin oturmasını hem klavyenin o noktadaki kalınlığını yakalar.
   - Bir ölçü, iki komşu perdedeki aynı noktanın ortalamasından **0,05 mm'den fazla** büyükse: o perdeyi pres takozuyla tekrar sık, yeniden ölç.
   - Hâlâ düşmüyorsa (klavye orada kalın olabilir) sayıyı daire içine al. Kart 27-P'deki düzleme onu alacak.
   - Fark **0,15 mm'den fazlaysa** dur, tabloyu bana at.
8. 🆕 Perde uçlarını şimdi eğeleme: klavye sapa yapıştırıldıktan sonra, bant çizgisine göre hepsi birlikte eğelenir ve yuvarlatılır (kart 26-U).

| Perde | Sol uç | Orta | Sağ uç |
|---|---|---|---|
| 0 | | | |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |
| 11 | | | |
| 12 | | | |
| 13 | | | |
| 14 | | | |
| 15 | | | |
| 16 | | | |
| 17 | | | |
| 18 | | | |
| 19 | | | |
| 20 | | | |

**Bitti, eğer**

- Hiçbir perdenin altında ışık yok, uçlar kalkık değil, kenarda keskin uç yok.
- Tablo dolu. Daire içinde sayı yok ya da hepsi komşularından en fazla 0,15 mm büyük.
- perde-terazisi-60 ile (alçak perdelerde) ve perde-terazisi-30 ile (üst perdelerde) üç perdeye birden koyduğunda sallanmıyor.

**Fazla gittin, eğer** bir perde sallanıyor (diğerlerinden yüksek): pres takozuyla tekrar oturt. Hâlâ yüksekse 🆕 **eğeleme**, tabloda işaretle. Bütün perdeler kart 27-P'de birlikte düzlenecek; tek bir perdeyi şimdi eğelemek onu diğerlerinden alçak bırakabilir.
**Süre** ~3 saat (düzletme ve ölçüm dahil).

### Kart 25-5 · Mini gövdede yuvarlatma denemesi
**Alet** raspa, 120 zımpara + zımpara takozu, R6 mastarı.
**Yap**

1. Kart 28-1'i (bölge 1) mini gövdenin iki yüzünde birebir uygula: kenarı mavi çizgiye kadar 6 mm yuvarlat.
2. R6 mastarını kenara oturt: iç köşesi kenara tam yaslanmalı, ışık sızmamalı.

**Bitti, eğer** elin alıştı, R6 ışık göstermiyor. Şimdi gerçek gövdede ne kadar süreceğini biliyorsun.

---

## Pazartesi 26 Ekim

### Kart 26-1 · Gövdeyi çıkarma ve düzlük kontrolü
**Alet** alüminyum cetvel, bir A4 kâğıt.
**Yap**

1. İşkenceleri sök, taşmış tutkalı keski ya da kartonla kazı.
2. Cetveli sapın üstüne (A yüzüne) kafadan gövdeye boylu boyunca koy. Ortada kâğıdın altına girip girmediğine bak (kâğıt ≈ 0,1 mm).

🆕 Kafa arkası plakası burada değil, perde düzlemeden sonra yapıştırılıyor (kart 27-K). Böylece klavye yapıştırılırken ve perdeler düzlenirken sap da kafa da düz tahtaya yaslanır.

**Bitti, eğer** kâğıt ortada cetvelin altına girmiyor ya da çok az giriyor.
**Fazla gittin, eğer** belirgin bir yay var: klavyeyi yapıştırırken sapı düz tahtaya sıkıca bastırarak düzelt (kart 26-2). Tek başına kurtarmaya çalışma, bana fotoğraf at.

### Kart 26-2 · Perdeli klavyeyi yapıştırma
**Alet** tutkal, 6 × 12 mm + 2 × 6 mm kavela, takoz1 (perde yuvalı), takoz2 (düz), 5–6 işkence, sap tahtası (kart 25-1), nemli bez, 🆕 yuva-dolgusu ve bir parça pişirme kâğıdı.
**Yap**

1. **Kuru dene:**
   - 🆕 Kart 25-4'teki geçici kısa kavelaları ve yuva dolgusunu klavyeden çıkar.
   - 6 uzun kavelayı klavyenin nokta deliklerinden A'ya geçir.
   - Klavyenin sıfır perdesi kafaya doğru olsun.
   - Takoz1'i perdeler yuvalarına girecek şekilde klavyenin üstüne koy, üstüne takoz2.
   - Sapın altı düz tahtada. 🆕 Kafa arkası plakası henüz yok: tahta kafanın altına kadar uzanır.
2. Sök. 🆕 Tarak yuvasına pişirme kâğıdına sarılı **yuva-dolgusunu** koy: tutkal yuvaya dolup donarsa tarak sonra oturmaz. Dolgu klavyeyle aynı hizada, takoz1 onun üstüne düz basar. **Tarağı ya da deneme eşiğini koyma:** klavyeden 4–5 mm taşarlar, takoz1 onların üstünde havada kalır ve klavyenin sıfır perde ucu yapışmaz. A'ya ince tutkal sür (klavyenin altına gelen yere). Kavelaların ucuna ve 12. perdenin iki deliğine de tutkal.
3. Klavyeyi kavelalarla yerine indir. 2 kısa kavelayı 12. perdenin deliklerine it.
4. Takoz1 + takoz2'yi koy. İşkenceleri 6 cm arayla sırayla sık; gövdeye giren kısmı da sık. Sapın altı düz tahtaya bassın.
5. Yanlardan taşan tutkalı nemli bezle sil.

**Bitti, eğer**

- Klavye kenarları sapın kenarlarıyla aynı hizada.
- Nokta kavelalarının tepesi klavyeyle aynı hizada, açık renkli daireler.
- Kenarda boşluk yok.

**Fazla gittin, eğer** bir kavela tepesi taşıyor: tutkal kuruyunca 320 zımparayla, sadece kavelanın üstünü zımparala; çevresi açılırsa bir damla klavye boyası.
**Süre / bekleme** 30 dk. **Bir gece** işkencede.

🆕 **17 Kasım'da böyle yapıldı:** 3 işkence yetti. Önce ortadaki (~12. perde), sonra kafa ucu (sıfır perdeden ~2 cm içeride), sonra gövde ucu; aralara 2–3 kg ağırlık. Takoz1'in altına pişirme kâğıdı (karton yok), işkenceler elle sıkı. Kenarların çoğundan tutkal taştı, birkaç yerden az. **Klavyenin kenarlarını perde uçlarına kadar zımparalama:** boydan boya kesik yuvalı klavyeyi bir arada tutan o 3 mm'lik kenar şeritleri.

### Kart 26-U · 🆕 Perde uçları: bant çizgisiyle eğeleme, uçlara japon
**Alet** kâğıt bant, kumpas, düz metal eğe (elindeki yeter, mini eğe gerekmez), 1000 zımpara, japon yapıştırıcısı, iğne ya da kürdan, telefon.

> **Neden:** 16 Kasım'da üç fotoğraftan ölçüldü (`tools/perde_analiz.py`): birkaç perdenin ucu yuva ucundan 0,3–1,2 mm taşıyor ve sol ile sağ eşit değil. Eğe sap boyunca, perde uçlarının yanından geçtiği için büyük eğe de sığar.

**Yap**

1. İşkenceleri sök (kart 26-2), yuva dolgusunu tarak yuvasından çıkar. Kenarlarda aralık var mı bak; varsa fotoğrafını at, ince tutkalla doldurulur. Kavela tepeleri taşıyorsa 26-2'deki gibi sadece kavelanın üstünü zımparala.
2. Klavyenin üst yüzünün iki kenarına, boydan boya, **iki kat** kâğıt bant yapıştır. Bant perdelerin arasından geçer, kenardan yan yüze biraz döner.
3. Kumpası **3,00 mm**'ye aç ve kilitle. Sabit çeneyi klavyenin yan yüzüne yasla, hareketli çenenin ucuyla bandın üstüne klavye boyunca çizgi çiz. İki yanda da. Çizgi yuvaların bittiği yer: perde uçları buraya kadar.
4. Taşan uçları yerinde eğele: eğe dik, yüzü klavyenin yan yüzüne paralel, **sap boyunca** sür. Sadece taşan ucun yanına değsin, çizgiye gelince dur. Perdenin tacına (üstüne) eğe değdirme, o kart 27-P'de düzlenecek. Bant yırtılırsa yenile.
5. Uçların sadece **üst köşesini** hafifçe yuvarla (~0,3–0,5 mm). **45° pah verme:** kalın E teli 12–20. perdelerde perdenin ucundan kayar. 1000 zımparayla parlat. Bantları sök.
6. **Japon yapıştırıcısı:** her perdenin iki ucunda, perdenin tahtaya girdiği yere iğne ucuyla tek damla. Tırnakla 20 saniye bastır. Taşanı hemen kâğıt havluyla al (aseton kullanma, verniği bozar). Hepsine birden sürme: birkaç perde sür, bastır, sonra devam.
7. 30 dakika sonra her ucu tırnakla yokla. Sonra aynı düzende üç fotoğraf çek (telefon tam üstte, klavye kadrajı dolduruyor, flaş yok) ve bana at: yeniden ölçülür.

**Bitti, eğer** hiçbir uç çizgiyi geçmiyor, sol ve sağ pay arasındaki fark ~0,3 mm'yi geçmiyor (8. perdede ~0,45 olabilir), elini kenar boyunca kaydırınca takılmıyor, hiçbir uç oynamıyor.
**Fazla gittin, eğer** bir ucu çizginin 0,5 mm'den fazla içine eğeledin: dur, fotoğraf at. Uç yuvarlak kaldıkça çalmayı etkilemez.
**Süre** ~1 saat, yapıştırıcı için 30 dk.

### Kart 26-3 · Mini gövde: mühür, maske, dolgu astarı
Kart 28-3 ve 28-4'ün provası.
**Yap**

1. Elipsin içini 240 zımparala, ince mat vernikle mühürle, 1 saat bekle.
2. Maske-deneme'yi elipsin kazınmış çizgisine oturt. Harf-deneme'yi ("ABC") bir köşeye yapıştır, kenarlarını tırnakla bastır.
3. Dolgu astarı 2 ince kat. Kart 30-1 kuralları geçerli.

---

## Salı 27 Ekim

### Kart 27-P · 🆕 Perde düzleme ve parlatma (bölge 2'den önce)
**Alet**

- Alüminyum su terazisi ya da düz cetvel (en az 40 cm), ince çift taraflı bant, terazi boyunca bir şerit 320 zımpara.
- Siyah keçeli kalem (asetat kalemi).
- perde-arası-maskeler (`30-maske`, 21 şerit).
- 400, 600, 1000 zımpara, küçük bir zımpara takozu.
- perde-terazisi-60 ve -30, kart 25-4'teki ölçüm tablosu, yumuşak fırça.
- Kart 25-1'deki 18 mm düz tahta ve karton.

> **Neden:** kart 25-4 perdeleri tek tek oturttu. Klavye yapıştırıldıktan sonra kalan küçük farkları (klavyenin kalınlığı, sapın düzlüğü) bu kart alır. Fabrikada her bas bu adımdan geçer. Sap arkası henüz oyulmadı, sap masada düz yatıyor; bu yüzden bölge 2'den önce.

**Yap**

1. Basın sırtını havlu serili düz masaya yatır. Sapın altına kart 25-1'deki 18 mm tahtayı, gövdenin altına aynı kartonu koy. Sap boydan boya dayansın, üstüne bastırınca esnemesin. 🆕 Kafa arkası plakası henüz yok: tahta kafanın altına kadar uzanır.
2. Maskeleri yapıştır: en geniş şerit sıfır perde ile 1. perde arasına, sonra daralarak gövdeye doğru. En dar şerit 20. perdeden sonra, klavyenin ucuna. Her şerit kendi aralığına oturur, perdelere değmez. Uçlarını klavyenin kenarlarından aşağı katla, boyalı kenar korunsun.
3. Bütün perdelerin tepesini keçeli kalemle boya, 1 dakika kurusun.
4. 320 zımparayı çift taraflı bantla su terazisinin düz yüzüne boydan boya yapıştır.
5. Teraziyi perdelerin üstüne sap boyunca koy, sıfır perdeden 20. perdeye hepsine değsin. **Bastırma**, sadece kendi ağırlığı. İki elle sap boyunca 4 kez ileri geri sür: önce ortadan, sonra biraz sol tarafa, sonra biraz sağ tarafa kaydırarak (tellerin geçtiği yerler).
6. Kaldır ve bak: kalemin silindiği yerler yüksekti, kalemin durduğu yerler alçak. Tablodaki daire içindeki noktalar ilk silinenler olmalı.
7. Her 4 sürüşte bir bak. Sürüş saymayı bırak, çizgiyi izle: her perdenin tepesinde **uçtan uca ince, parlak bir çizgi** belirince **dur.**
8. **Yuvarlat:** perde tepelerini yeniden kalemle boya. 400 zımparayı küçük takoza sar, her perdenin üstünde **perde boyunca** (sap boyunca değil) sür, tacın iki yanına doğru hafifçe yuvarlayarak. Tepedeki parlak çizgi incelip kalem iki yanda kaybolunca dur. Sonra aynı şekilde 600, 1000.
9. Metal tozunu fırçayla al, maskeleri sök. Perde terazileriyle kart 25-4'teki kontrolü tekrarla.

**Bitti, eğer**

- 21 perdenin hepsinde uçtan uca bir parlak çizgi oluştu, 8. adımda yuvarlandı.
- Perdeler parlak, tepede düz bir şerit görünmüyor.
- Teraziler hiçbir yerde sallanmıyor.

**Fazla gittin, eğer**

- **Diğer bütün perdelerde çizgi var ama biri hâlâ hiç parlamıyor:** o perde alçak. **Dur**, diğerlerini ona indirmeye çalışma. Tabloyu ve bir fotoğrafı bana at.
- **Bir perdenin tepesindeki düz şerit 1 mm'den geniş:** o perde fazla düzlendi. 8. adımla yuvarlamaya çalış. Olmuyorsa taç eğesi gerekir, bana yaz. Sesi bozmaz.

**Süre** 1,5–2 saat.

### Kart 27-K · 🆕 Kafa arkası plakası (perde düzlemeden sonra)
**Alet** kafa-arkası plakası, tutkal, 2–3 işkence, 2 küçük düz tahta, nemli bez, kürdan, bir burgu, kurşun kalem.

> **Neden şimdi:** burgunun burcu ancak 3 kat kalınlığındaki kafayı sıkıyor; bu plaka kafanın arkasına üçüncü kat. Plaka kafanın arkasından 5,8 mm aşağı sarkar. Daha önce yapıştırılsaydı klavye yapıştırılırken (26-2) ve perdeler düzlenirken (27-P) sap tahtaya boydan boya yaslanamazdı.

**Yap**

1. Kuru dene: plakayı yazılı yüzü dışarı bakacak şekilde (tarama ve "KAFA ARKA" görünür) B'nin kafasına koy, taralı ucu sapa doğru. Kenarlarını kafanın kenarlarıyla hizala.
2. Bir burgunun boynunu arkadan plakanın ve B'nin deliklerinden geçir, dört delikte de dene: boyun rahat girmeli. Plakanın delikleri 0,6 mm bol, B'ninkiler tam ölçü; plaka hizalıyken B'nin deliği plakanın deliğinin ortasında görünür.
3. Hizalıyken kafanın iki kenarına, plakadan B'ye ve A'ya geçen birer kurşun kalem çizgisi çiz. Yapıştırırken bu çizgileri karşı karşıya getireceksin.
4. Plakaya ince tutkal sür, deliklere 3 mm kala dur. Yerine koy, kalem çizgilerini hizala.
5. Sıkmadan önce burgunun boynunu dört deliğe hızlıca sokup çıkar: hepsine rahat giriyorsa plaka doğru yerde.
6. Kafanın önüne ve plakanın üstüne birer düz tahta, 2–3 işkence. Plaka kayarsa işkenceleri gevşet, çizgilere göre it, yeniden sık.
7. Taşan tutkalı nemli bezle sil, deliklerin içini kürdanla temizle.

**Bitti, eğer**

- Kalem çizgileri karşı karşıya, plakanın kenarı kafanın kenarıyla aynı hizada (en fazla 0,5 mm).
- Tutkal donunca bir burgunun boynu dört deliğe de arkadan rahat giriyor.

**Süre / bekleme** 20 dk iş. İşkenceler 1 saat sonra sökülebilir. Rampayı oymadan (kart 27-1) önce en az 3 saat, mümkünse bir gece bekle; bu arada bölge 3'e (kart 27-2, topuk) geçebilirsin.

### Kart 27-0 · Önce deneme sapta pratik (20–30 dk)
Kart 27-1'i deneme sapta birebir yap. N3 mastarı deneme sapın 3. perdesine denk geliyor. Mastar ışık göstermeden oturuncaya kadar çalış. Sonra gerçek sapa geç.

### Kart 27-1 · Bölge 2 · Sap arkası
**Alet** raspanın düz yüzü, 120 zımpara + zımpara takozu, 180 zımpara, N3, N7, N12 mastarları.
🆕 **Önce:** kafa arkası plakası (kart 27-K) en az 3 saat önce yapıştırılmış olmalı.
**Yap**

1. Sapın arkasında (B'nin yüzü) iki kenarda **tarama**, ortada **orta çizgi** var. Orta çizgi sapın en derin noktası: **dokunma.** 🆕 İki "2" dairesi taramanın içinde; oyunca giderler.
2. Raspayı sap **boyunca** sür, asla enine değil. Önce B'nin taralı köşelerini yaklaşık 45° pahla al.
3. Tarama kaybolunca pahı yuvarlat. A'nın kenarına doğru devam et. A/B tutkal çizgisi sapın yanında **düzgün bir şerit** olarak görünmeye başlar. Bu şerit ilerleme çubuğun: her yerde aynı genişlikte ve aynı yükseklikte olmalı.
4. Mastarları ilgili perdede dene: N3 3. perdede, N7 7. perdede, N12 12. perdede. Mastarın açık üstü perdelerin üstünden geçer, iki dikey kenarı klavyenin yanlarına yaslanır.
5. Mastar nereye değiyorsa orayı al, nerede ışık varsa oraya dokunma.
6. 🆕 Sapın kafaya geçtiği yer: B sapı kafadan dar, kafa arkası plakası da sapa doğru taralı bir uçla bitiyor. Taralı ucu **rampa** yap: durma çizgisinde plaka tam kalın, sap tarafındaki ucunda B'nin yüzüne iner (kart 27-2'deki topuk rampası gibi). Rampanın yanlarını ve B'deki basamağı yuvarlatarak sapın arkasına bağla. Durma çizgisinden kafaya doğru geçme: burgu kutuları orada düz yüze oturuyor.
7. 120 ile bitir, sonra 180.
8. 🆕 **Son temizlik** (mastarlar ışık göstermeden oturduktan sonra): sapın ve kafanın arkası boyanmıyor, vernikle doğal kalıyor; yanık çizgi kalmasın.
   - Orta çizgiyi ve rampanın durma çizgisini 180 zımparayla, sap boyunca hafifçe sil.
   - Sapın yanlarında, A'nın klavyenin hemen altındaki kenarında lazer yanığından siyah bir çizgi kalıyor; oyma oraya değmiyor. Düz takozla, sap boyunca 120 → 180 ile al. Klavyenin boyalı kenarına zımpara değdirme.

**Bitti, eğer**

- Hiç tarama kalmadı; 8. adıma kadar orta çizgi görünüyordu (fazla oymadın).
- 🆕 8. adımdan sonra sapın arkasında, yanlarında ve kafa arkasında yanık çizgi yok.
- A/B şeridi düzgün.
- Üç mastar da ışık göstermeden oturuyor.
- 🆕 Kafa tarafındaki rampa düz; 8. adıma kadar durma çizgisi rampanın başı olarak duruyordu.

**Fazla gittin, eğer** mastar sallanıyor ya da şeritte bir çukur var. Dur, 180'e geç, sadece mastarın değdiği yerleri zımparala. Orta çizgi kaybolduysa o bölgede artık sadece kenarlardan al.
**Süre** 1,5–2 saat.

### Kart 27-2 · Bölge 3 · Topuk
**Alet** raspa, eğe, 120/180 zımpara.
**Yap**

1. 1. katmanın arkasında, sapın gövdeye girdiği yerde taralı bir bant ve topuktan 30 mm önde bir **durma çizgisi** var.
2. Durma çizgisinden sapın arkasına doğru bir **rampa** yap: çizgide gövdenin arka yüzü, sap tarafında sapın arkası. 1, 2 ve 3. katmanların uçları bu rampada eğimli görünecek.
3. Rampanın yanlarını sap profiline yuvarlayarak bağla. Elin sap arkasından gövdeye kayarken takılmamalı.

**Bitti, eğer** tarama gitti, rampa düz ve eğimli, durma çizgisi rampanın başı olarak duruyor, elinde basamak hissetmiyorsun.
**Fazla gittin, eğer** durma çizgisini geçtin: rampa uzar ama zarar yok; çizgiyi yeni başlangıç say.
**Süre** 45 dk.

### Kart 27-3 · Mini gövdeye renk denemesi
Kart 30-1'deki kat sırasını mini gövdede uygula: 320 → gümüş → kırmızı → vernik. Kaç kat kırmızıda istediğin rengi bulduğunu yaz; Cuma aynısını yapacaksın. Maske kenarı kirlendiyse kart 28-3'teki mühür adımını kontrol et.

---

## Çarşamba 28 Ekim (arife)

### Kart 28-1 · Bölge 1 · Gövde kenarları
**Alet** raspa, 120 zımpara + takoz, R6 mastarı.
**Yap**

1. Gövdenin ön yüzünde (A) ve arka yüzünde (1) kenara 6 mm mesafede mavi **durma çizgisi** var.
2. Kenarı önce 45° pahla al, sonra yuvarlat. Kenardan çizgiye doğru çalış, çizgide dur. Ön yüz, arka yüz, sonra yan yüzün ortasını birleştir.
3. Boynuzların ve kesiklerin içinde küçük, yuvarlak takozlu zımparayla çalış.
4. R6 ile her 5–10 cm'de kontrol et.

**Bitti, eğer**

- Çizgi hâlâ duruyor ama yuvarlatma tam çizgide bitiyor.
- R6 ışık göstermiyor.
- Yan yüzde düz bir şerit kaldı (30 mm kalınlığın ortası).

**Fazla gittin, eğer** çizgiyi geçtin: o bölgeyi bırak, çevresini ona uydur. Resim alanlarına doğru hiç gitme; onlar çizginin 1 mm içinde başlıyor.
**Süre** 1,5–2 saat.

### Kart 28-2 · Bölge 4 · Kafa kenarları
**Alet** eğe, 180 zımpara, R3 mastarı.
**Yap** 🆕 Önce kafanın kenarında üç katı (A, B, kafa arkası) düz zımparayla aynı hizaya getir. Sonra ön (A) ve arka (kafa arkası) yüzdeki 3 mm durma çizgisine kadar kenarları yuvarlat. Kafanın sivri uçlarını kırma; yumuşak yuvarlat.
**Bitti, eğer** R3 ışık göstermiyor, sivri uçlar sağlam.

### Kart 28-3 · Zımpara ve mühür
**Alet** 180 + 240 zımpara, toz alma bezi, mat vernik, küçük fırça.
**Yap**

1. Bütün gövde ve kafa ön yüzü 180, sonra 240. Kazıma çizgileri boyanacak yerlerde kalsın, astar örtecek.
2. Perde uçlarını bir daha kontrol et (kart 25-4/7).
3. **Resim alanı A ve B** ile (isim varsa) **kafadaki isim yeri**: 240 ile temizle, tozunu al, **ince bir kat mat vernik** sür. Kazınmış çizgiyi biraz geç. Mühür, bant kenarından boyanın kontrplağa emilmesini engeller.
4. 1 saat kurusun.

### Kart 28-4 · Maskeleme
**Alet** maske-A, maske-B (isim-şablonu), krep bant, ince bıçak, pişirme kâğıdı.
**Yap**

1. Maskeyi pişirme kâğıdından soy, kazınmış çizgiye **tam** oturt. Kenarını tırnakla ya da kart kenarıyla iyice bastır.
2. İsim varsa: harfleri bir parça krep bandın yapışkan yüzüne topla (transfer bandı). Çerçeve şeridinin köşelerini kafadaki iki artıya oturt, bastır, transfer bandını kaldır. Harfler kalır, çerçeveyi sök.
3. Boyanmayacak yerleri kapat:
   - **Klavye** perdelerle birlikte.
   - **Sapın arkası ve yanları** topuk rampasının bittiği yere kadar. Sınır gövdeye dik düz bir bant çizgisi.
   - **Kafanın arka yüzü**, kenar çizgisinden kesilerek.
4. Burgu deliklerine kâğıt rulo sok. Arka açıklığın içi boyanmasa da olur.

**Bitti, eğer** bant kenarlarında kabarcık yok, maskeler çizgiye tam oturuyor.

### Kart 28-5 · Dolgu astarı 1–2
**Yap** Kart 30-1'in kurallarıyla 2 ince kat gri dolgu astarı (kat arası kutudaki süre). Bir gece kurusun.

### ⚖️ KARAR NOKTASI · Çarşamba gecesi
Bölge 1–4 bitti ve dolgu astarı atıldıysa **Cuma şeker elma**.
Bitmediyse **kart 28-Y** (yedek plan): şekillendirmeye Cuma devam edersin, Cuma gecesi yedek boyayı yaparsın.

### Kart 28-Y · Yedek boya planı (bir gün)
**Alet** şeffaf kırmızı su bazlı renkli vernik (Cuma alınan), fırça/bez, parlak akrilik vernik.
**Yap**

1. Maskeler ve mühür aynen (kart 28-3, 28-4). Astar **yok**.
2. Gövdeyi 240 ile bitir, tozunu al. Şeffaf kırmızıyı ince ve eşit sür, damar yönünde. 1 saat kurusun, ikinci kat.
3. Ertesi sabah 2–3 ince kat parlak akrilik vernik (kart 30-1 kuralları).

**Bitti, eğer** renk eşit, huş damarı kırmızının altından görünüyor (bu planın görüntüsü bu).

---

## Perşembe 29 Ekim · doğum günü
Atölye yok. Boya kürleniyor.

---

## Cuma 30 Ekim · akşam

### Kart 30-1 · Boya: gümüş, şeker kırmızısı, vernik
**Alet**

- 320 zımpara, toz alma bezi.
- Metalik gümüş, transparan kırmızı ×2, parlak akrilik vernik.
- Maske, eldiven, askı teli.
- Saç kurutma makinesi.

**Kurallar**

- **≥ 15 °C**, kuru, havalandırılan ama rüzgârsız bir **iç** oda.
- Akşam dışarıda boyama: nem verniği sütleştirir.
- Dört kutu **aynı marka**.
- Kutuyu 2 dk çalkala.
- 20–25 cm mesafeden, parçanın dışından başlayıp dışında bitirerek, ince kat.
- Akıntı yapacak kadar kalın sıkma.
- **Kat arası kutunun üstündeki süre.** Kutuda "X dk içinde ya da 24 saat sonra" yazıyorsa arada (1–24 saat) kat atma, kırışır.

**Yap**

1. Astarı 320 ile hafifçe zımparala, toz alma beziyle sil. Sapın tutulacağı yerden (topuk rampasındaki bant) gövdeyi askıya ya da bir sopaya bağla.
2. **Gümüş:** 2 ince kat. Eşit gri-gümüş, alttaki astar görünmüyor.
3. **Şeker kırmızısı:** 3–4 çok ince kat, kat arası kutudaki süre. Her kat koyulaştırır. Mini gövdede (kart 27-3) bulduğun kat sayısında dur. Kenarlar biraz koyu olur, bu şeker elmanın görüntüsü.
4. **Vernik:** kutu izin veriyorsa bu gece 2–3 kat, kat arası kutudaki süre. "24 saat" kuralı varsa **bütün vernik katlarını bu gece bitir**, Cumartesi sabahı vernik atma.
5. Son kattan sonra yüzey **elle dokununca yapışmayınca** (30–60 dk) maskeleri sök. Bandı kendi üstüne geri katlayarak, yavaş çek. Takılırsa kenarı jiletle hafifçe çiz.

**Bitti, eğer** renk eşit, akıntı yok, maske kenarları temiz, resim alanları ve isim çıplak huş.
**Fazla gittin, eğer**

- **Akıntı:** dokunma. Kuruyunca 600 zımpara + bir kat vernik.
- **Vernik sütleşti (nem):** saç kurutma makinesiyle ılık hava tut, çoğu zaman açılır.
- **Toz tanesi:** kuruyunca 600 ile al.

**Süre / bekleme** ~2,5 saat. Bir gece kurusun, sıcak odada.

---

## Cumartesi 31 Ekim

### Kart 31-1 · Sabah: son vernik (kutu izin veriyorsa)
Kart 30-1/4'teki kurala göre: kutu sorun çıkarmıyorsa 1 kat daha. Yoksa geç.

### Kart 31-2 · Yağ
**Alet** gıdaya uygun ahşap yağı, bez, eldiven.
**Yap** Sapın arkası, yanları ve kafanın arkası: ince sür, 10 dk sonra fazlasını sil. **Boyaya ve resim alanlarına değdirme.**
**Süre / bekleme** 1 saat sonra tutulabilir.

### Kart 31-3 · Montaj
**Alet** tornavida, matkap + 1,5 mm, 2 mm, 2,5 mm, 3 mm uçlar, bant (matkap ucuna derinlik bayrağı), kumpas, cetvel, 15 mm anahtar.

🆕 **Matkap (Bosch GSB 18V-65) ayarı:** 1. vites, darbe kapalı, tork 3–5'ten başla. Pleksiden geçen vidalarda son turu elle at: pleksi çatlar.

**Yap**

1. **Burgular:** 🆕 DJ242B'nin boynunu arkadan deliğe sok. Boyun (12 mm) kafanın içinde kalır: burgu yerinde kafa 3 kat (17,5 mm), pul gerekmez. 🆕 Paketlerde sol ve sağ yazmıyor; burgular kulağın yerinden ayrılıyor (arkadan, gri disk sana dönük, anahtar sağa bakarken). **Kulağı aşağıda olan ikisi E ve A teline, yukarıda olan ikisi D ve G teline.** Böylece anahtarlar kafanın kenarından dışarı, anahtarın mili (sonsuz vida) sıfır perde tarafına bakar; ters takılırsa kutular kafanın kenarındaki yuvarlatmaya biner. Kontrol: takınca anahtarın mili sıfır perdeye yakın tarafta olmalı. Önden pulu ve altıgen burcu tak; burç kafanın içinden inip boyna vidalanır. Elle sonuna kadar çevir: pul tahtaya dayanınca durur. Sonra 15 mm anahtarla çeyrek tur. 🆕 Burç sonuna kadar dönüp burgu hâlâ oynuyorsa dur, bana yaz. Kulak vidaları için 1,5 mm öncü delik, 7 mm derin (matkap ucuna bant bayrak, burgu yerindeyken). Vidaları sıkma, otursun.
2. **Tarak:** klavyedeki yuvasına it. Tutkal yok (ters çevirme ihtimali var). Tarak-yedek kutuda dursun. Asıl tarak ters çevrilince de aynı işi görür.
3. **Askı pimleri:** biri kuyruğun ortasında, gövde kalınlığının tam ortasında (her iki yüzden 15 mm), diğeri uzun boynuzun ucunda. 3 mm öncü delik. Kuyruktaki pim ileride elektronik jakla değişecek. Üçüncü pim kutuda: ters çevrilirse öbür boynuza.
4. **Arka kapak:** "İÇ YÜZ" yazısı içe. Delikleri kılavuz yap, 2 mm öncü delik, 🆕 4 × **2,9 × 13 DIN 7981** yuvarlak başlı sac vidası (PH1). 3,5 mm vida kapağın 3,6 mm'lik deliğinde pleksiyi çatlatır; 3 × 10–12 yuvarlak başlı vida (SPAX) Bauhaus'ta yoktu.

### Kart 31-4 · Köprü, teller, oktav ayarı
**Alet**

- Köprü-taban, köprü-K0 + köprü-T0, eşik+0.0 (diğer eşikler ve K/T çiftleri yanında).
- Köprü-şablonu, işkence + yumuşak bez, teller, akort cihazı.
- Matkap + 2,5 mm uç, 4 × 3,5 × 16 yuvarlak başlı vida (🆕 Suki, PZ2, alındı). Pul yok: başın altı düz, 7,2 mm'lik baş köprüye tam oturuyor.

**Yap**

1. **Köprüyü kur:** alttan üste taban → K0 → T0. Yazılar alt yüzlerde. **Tutkal yok.** Plakaları sadece 4 vida tutacak. Eşik+0.0'ı yuvaya, en geniş çentiği **E (kalın) tel** tarafına gelecek şekilde koy.
2. **Köprü-şablonu:** çentiğini klavyenin gövdedeki ucuna geçir, şablonun iki rayı gövdeye otursun. Köprüyü raylar arasına koy.
   - Eşiğin ortası rayların üstündeki çentiklerde **0**'a gelsin. 0 = 508 mm skala.
   - Eksi (−) çentikler kuyruğa doğru, en fazla −10. −8'den sonra köprünün arka köşeleri kenar yuvarlatmasına biraz biner; −10'a kadar sorun değil.
3. Köprüyü işkenceyle tut (gövdenin altına ve üstüne yumuşak bez).
4. **Teller:**
   - 🆕 Telin ucundaki metal pulu çıkar: telin düz ucundan kaydırıp al. Pul kullanılmıyor.
   - 🆕 Telin düz ucunu köprünün arkasından, T plakasının arka şeridinin altındaki kanala sok, yarıktan yukarı çıkar. Siyah tutucu köprünün arka yüzüne yaslanır.
   - Tel eşiğin üstünden, sıfır perdenin üstünden, taraktaki yuvasından geçip burguya gider.
   - 🆕 Burguda **kilit sargı:** milin yarığı bu tellere dar, kullanılmıyor. Teli milden ~5 cm fazla bırak. Ucu milin arkasından bir tur dolaştır, sıfır perdeden gelen telin altından geçir, yukarı kıvır. Ucu tutarak burguyu çevir: gelen tel ucun üstüne sarılıp onu kilitler.
   - **Sargılar aşağı doğru** insin, en alttaki sargı burca yakın olsun. Bu, teli sıfır perdeye bastırır. E telinde milde ~2 tur yer var.
5. Akort: **E A D G** (bas gitarla aynı). Kauçuk tel çok esner: teli gövdeden hafifçe çekip uzat, tekrar akort et, 3–4 kez.
6. **Oktav ayarı:** her tel için önce açık teli, sonra 12. perdeye basıp aynı teli çal. Akort cihazında 12. perde açığa göre kaç sent tiz (+) ya da pes (−), yaz.
7. **Dört telin ortalaması** tiz ise köprüyü **kuyruğa doğru** kaydır, pes ise sapa doğru. Kural: **10 sent ≈ 3 mm.** Kaydırınca tekrar akort et, tekrar ölç.
8. Ortalama tuttu ama **E ile G arasındaki fark ~20 sentten fazla** ise eğimli çift tak:
   - E, G'den daha tiz ise **pozitif** eğim (E ucu geride): fark × 0,3 mm'ye en yakın çift (+2 ya da +4).
   - E daha pes ise negatif (−2, −4).
   - K ve T **aynı numaralı** olmalı.
9. **Aksiyon (tel yüksekliği):** 12. perdenin tepesi ile E telinin altı arası.
   - Set: eşik−1.0 = 2,50 mm, −0.5 = 2,75, 0.0 = 3,00, +0.5 = 3,25, +1.0 = 3,50.
   - Bir perdede cızırtı varsa bir üst eşik. Basmak zor ve cızırtı yoksa bir alt eşik.
10. Her şey tamamsa:
    - İşkence takılıyken köprünün 4 deliğinden 2,5 mm öncü delik aç. 🆕 Matkap ucuna **~16 mm**'de bant bayrağı koy: köprü ~9 mm, tahtaya ~7 mm girmeli (vida 16 mm).
    - Vidaları tak, **elle sıkı, fazla değil**. Pleksi çatlar.

**Bitti, eğer** dört telin 12. perdesi ±10 sent içinde, cızırtı yok, köprü vidalı ve sapın orta çizgisinde.
**Fazla gittin, eğer** şablondaki −10 çentiğine geldin ve hâlâ tiz: bana yaz (eşik kalınlığı ve tel ölçüsünü kontrol ederiz).
**Süre** 1,5–2 saat.

### Kart 31-5 · Manyetik kapakları
**Alet** cetvel, 2 mm ve 3,5 mm uç, 🆕 4 × **2,9 × 6,5 DIN 7981** yuvarlak başlı sac vidası (PH1). Kapaklardaki delikler 2,9 mm: 3,5 mm uçla, matkap kapalı, ucu elle çevirerek aç. Yedek yol: 2,2 × 6,5 sac vidası (hırdavatçıda), delik açmadan. Kapak 1'in altında pil cebi var: ~8,5 mm'den uzun vida içeri taşar.
**Yap**

1. Kapakları tellerin altına, sap ekseninde ortala; teller iki kapağın ortasından geçsin.
2. Konumları **kuyruk ucundan**, orta çizgi boyunca ölç:
   - **Manyetik-kapağı-1** (köprü tarafı) **67,5 mm**'de başlar.
   - **Manyetik-kapağı-2** **122,8 mm**'de başlar.

   Kapak 1'in yeri önemli: düğme-deliği-kılavuzu ileride ona oturacak.
3. Delikleri kılavuz yap, 2 mm öncü delik (2,2 mm vidayla 1,5 mm), ~4 mm derin (uca bant bayrak). Vidala, son turu elle.

### Kart 31-6 · Akort ve oturtma
Gün boyu birkaç saatte bir akort et; kauçuk teller ilk günler esner. Gece yatmadan akort et, saati yaz.

---

## Pazar 1 Kasım

### Kart 1-1 · Teslim kontrolü
Hepsi geçmeli:

- [ ] **Akordu gece boyunca tutuyor:** sabah dört tel ±10 sent içinde.
- [ ] **12. perde akortlu:** her tel ±10 sent içinde.
- [ ] **Perde cızırtısı yok:** her teldeki her perde normal çalınınca temiz.
- [ ] **Sap düz:** perde-terazisi hiçbir yerde sallanmıyor, tel sapın kenarından kaymıyor, klavye kalkmamış.
- [ ] **Tutması rahat:** kucağında, ön kolu gövdenin üstündeyken sap aşağı düşmüyor (askıyla daha da rahat).
- [ ] **Boya:** yapışkan değil, maske kenarları temiz, resim alanları çıplak huş.

### Kart 1-2 · Paketleme

- Kutuya:
  - tarak-yedek
  - kullanılmayan eşikler ve köprü-K/T çiftleri
  - üçüncü askı pimi
  - mat vernik (resimlerinin üstüne)
  - akort cihazı

- Not kartı fikri: *"Yeni teller ilk hafta her gün akort ister. Bu bas şimdilik sessiz bir pratik aleti, amfiyle çalan kısmı yakında geliyor."* Fişsiz çalınca sesi kısık olacak; bunu önceden söylemek sürprizi korur, hayal kırıklığını önler.
- Kafa yazısı, burgu anahtarları ve köprü çarpmasın diye sapı ve kafayı bir bezle sar.

---

## SONRA · Elektronik (1 Kasım'dan sonra)

Her şey arka kapaktan giriyor; boyalı yüzeyde yeni dikiş yok.

### Kart S-1 · Jak deliği
**Alet** jak-kılavuzu (1, 2, 3a, 3b, 4), işkence, 5 mm ve 12 mm matkap ucu, bant, yumuşak örtü.
**Yap**

1. 🆕 Arka kapağı sök. Basın **sırtı aşağı** (arka yüzü masada) gelecek şekilde yumuşak örtülü düz masaya yatır. Ön yüzde köprü, klavye ve burgular olduğu için yüzüstü yatırma; gövde masaya düz oturmaz, kılavuz yanlış yüksekliği gösterir.
2. Kılavuz parçalarını kuyruğun etrafına sırayla üst üste diz: masada 1, üstüne 2, sonra yan yana 3a ve 3b (aralarındaki 5,2 mm yarık kuyruğun ortasına bakar), en üstte 4. Kılavuzun kavisli kenarı kuyruğa sarılmalı. İşkenceyle tut.
3. Askı pimini sök. Kuyruğa bant yapıştır (boya kırılmasın).
4. 5 mm öncü matkabı yarıktan sür, içerideki boşluğa çıkana kadar del.
5. Kılavuzu kaldır. 12 mm ucu (ya da jakın istediği çapı) öncü deliği takip ederek del, yavaşça.
6. Jakı (uç pimli preamfi) takarken iç somunu arka kapak açıklığından tut. Uç pimli jak askı piminin yerini alır.

### Kart S-2 · Ses düğmesi deliği
**Alet** düğme-deliği-kılavuzu, bant, 3 mm uç, kademeli matkap ucu. 🆕 Düğme başlığı için: düğme-1, düğme-2, düğme-3 (levha 2'den, bir takım yeter), pot milinin çapında matkap ucu, tutkal, 180 zımpara, klavye boyası, mat vernik.
**Yap**

1. Kılavuzun penceresini köprü tarafındaki manyetik kapağına (manyetik-kapağı-1) geçir, düz otursun.
2. Kılavuzun küçük deliğinden 3 mm öncü delik. Gövdenin üstü burada sadece A katmanı (6 mm), altında boşluk var.
3. Bant yapıştır, kademeli uçla düğme miline göre büyüt.
4. Potu içeriden arka açıklıktan yerleştir.
5. 🆕 **Düğme başlığı** (satın alınmıyor, lazerle huştan):
   - Pot milinin çapını kumpasla ölç. Düğme-1 ve düğme-2'nin 3 mm öncü deliğini bu çapa büyüt, delik sıkı olsun.
   - Üç diski tutkalla: alttan üste 1, 2, 3, düğme-3'ün kazınmış yüzü yukarıda. Deliklere matkap ucunu geçirip hizala, tırtıklı kenarları cetvele dayayıp üst üste getir. Bir saat ağırlık altında beklet.
   - Üst kenarı kazınmış halkaya kadar 180 zımparayla yuvarla. Yanları hafifçe zımparala, lazer yanığı gitsin.
   - Klavye boyasıyla boya (ya da doğal bırak), mat vernik. İşaret çizgisi kazılı kalır.
   - Mile it. Gevşekse deliğe bir damla epoksi.

**Bitti, eğer** düğme milde sallanmıyor, işaret çizgisi okunuyor, kenarı ele batmıyor.
Yedek takım kutuda dursun.

### Kart S-3 · Piezo

1. Piezo şeridin kalınlığını ölç, `olcumler.toml` içinde `piezo = …` yaz, dosyaları yeniden üret.
2. Yeni eşikler piezo kadar kısa çıkar, sadece eşik setini kes.
3. Teller gevşer, köprü vidaları açılır, plakalar kalkar.
4. Şerit eşik yuvasının dibine yatar. Kablo yuvanın **tiz ucundaki** (G tarafı) yarıktan aşağı, gövdedeki kablo yarığından boşluğa iner.
5. 9V pil ve preamfi arka kapaktan girer, pil B cebine oturur.
6. Köprü aynı deliklere geri vidalanır, oktav ayarı yeniden kontrol edilir.

---

## Sorun çıkarsa

| Sorun | Ne yap |
|---|---|
| Perde ucu kalkıyor | Ucun altına bir damla ince japon yapıştırıcısı, takozla 1 dk bastır. Tekrar kalkarsa perdeyi çıkar, ucu tekrar düzelt, yeniden çak. |
| Perde yuvasında gevşek | Yuvaya bir damla japon yapıştırıcısı, perdeyi bastır. Çok gevşekse deneme kartında bir dar yuva seç, klavyeyi yeniden kes. |
| Katmanlar pime oturmuyor ya da kaydı | Katman ters: çevir (pimler simetrik değil). Tutkal donduysa kaymayı bölge 1'de yuvarlatma sırasında al; 1 mm'ye kadar sorun değil. |
| Yapıştırmadan sonra sapta yay var | Klavyeyi yapıştırırken sapı 18 mm düz tahtaya sıkıca bastırıp düzelt (kart 26-2). Klavye yapıştırıldıktan sonra fark edersen bana yaz; 🆕 küçük bir yayı kart 27-P'deki perde düzleme alır. |
| Boya aktı | Dokunma. Kuruyunca 600 zımpara, bir ince kat. |
| Vernik sütleşti | Nem. Saç kurutma makinesiyle ılık hava. Açılmazsa kuruyunca 600 + sıcak odada bir kat. |
| Maske kenarından boya sızdı | Mühür atlanmış ya da kenar bastırılmamış. Kuruyunca kenarı kazıma çizgisinden ince bıçakla hafifçe kazı. Resim alanı zaten onun çizeceği alan; küçük taşma çizimle örtülür. |
| Tel taraktan çıkıyor | Sargı burguda yukarıda kalmış: teli gevşet, sargıları aşağı doğru yeniden sar. Yuva çok genişse tarak-yedek'i dene. |
| Oktav ayarı tutmuyor (köprü yetmiyor) | Önce eşiğin oturduğunu ve telin eşikteki çentikte durduğunu kontrol et. Tek tel kaçıyorsa eğimli K/T çifti. Hepsi çok tizse ve şablonda −10'dasın: bana yaz. |
| Cızırtı | Hangi perde ve tel? Tek perdede ise o perde yüksek (perde terazisi). Her yerde ise bir üst eşik. |
| Sap kafa tarafında aşağı düşüyor | Askı tak, ön kolunu gövdeye koy. Burgu sargısı fazla uzunsa kısalt. |
