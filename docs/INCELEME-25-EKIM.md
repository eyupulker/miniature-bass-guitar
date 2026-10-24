# Usta gözüyle inceleme · 25 Ekim gecesi, kesimden önce

Bu dosya iki incelemenin birleşimidir: benimki ve ikinci bir review agent'ınınki. İkincisinin her iddiasını kodla doğruladım; katılmadıklarım 6. bölümde.

**Kapsam:**
- `olcumler.toml`, `tools/cutfiles.py`, `cut/` (rapor ve 6 levha), `geometry/`
- `docs/yapim-kilavuzu.md`, `docs/alisveris-listesi.md`

**Sürüm:** commit `ea152b8` (kafa arkası plakası, takoz, perde teli ölçüsü dahil). Bu not dışında hiçbir dosyaya dokunmadım.

## ✅ Uygulandı (25 Ekim, ~01:45)

Bu nottaki "yarından önce" maddeleri dosyalara işlendi. Dosyalar yeniden üretildi: 44 kontrol tamam. Yeni kontrol, 1. kattaki yazının arka kapağın altında kaldığını doğruluyor.

**Kesim dosyaları (`tools/cutfiles.py`, `cut/`):**
- **Yuva dolgusu:** levha 1'e iki adet 36,7 × 2,85 mm'lik kontrplak "yuva-dolgusu" eklendi (1.9, 2.1, 2.2).
- **Jak kılavuzu:** beş parçaya "JAK 1" … "JAK 4" yazısı kazınıyor; yazılı yüz yukarı (1.8).
- **Doğal yüzeydeki kazımalar** (5.1):
  - Kafa arkasındaki "KAFA ARKA" ve "2" rampanın üstüne alındı.
  - Sap arkasındaki iki "2" taramalı banda alındı; orta çizgi kesintisiz.
- **1. kat:** "1 ARKA" ve "1" arka kapağın altına, "3" topuk rampasının içine alındı (5.2).
- **Hatalı değer kontrolü:** kerf ve kart değerleri için giriş kontrolü eklendi. Deliği ölçmek gibi bir hatada dosya üretimi durur (5.6).
- **Tel–burgu açıklığı kontrolü** gerçek mil çapıyla hesaplanıyor (3,5 mm) (5.6).
- **Rapor:**
  - Mavi katman *Line/Cut* uyarısı.
  - Ayrı plakada deneme ve "plakayı oynatma" notları.
  - Sıfır perde açıları ve tel bastırıcı notu; yanlış "tarak bastırır" cümlesi düzeltildi (1.1, 1.3, 3.1).
- **R12 DXF:** RDWorks DXF'i açmazsa diye `cut/r12/` içinde eski biçim kopyalar (1. bölüm, kesim sırasında).

**Kılavuz (`docs/yapim-kilavuzu.md`, `.html`):**
- **24-1:** çizgi modu uyarısı, çerçeve tuşu, R12, plakayı düz bastırma, "plakayı oynatma".
- **24-2:** plaka ölçüsü ve levha numaraları; deneme ayrı plakada; hafif kazıma; perde üst yüzden; kavela; burgunun üç ölçüsü.
- **24-3:** yuva dolgusu, klavyeye kalemle ok, JAK etiketleri, yüzler kutusu.
- **24-5:** mini gövde yapıştırmasında kronometre.
- **25-1:** sap tahtası en fazla 4 cm geniş, 45–50 cm; kafaya da işkence.
- **25-3:** 6 geçici 1 kat kavela parçası.
- **25-4:** klavyenin altına pişirme kâğıdı; 1 kat kavela parçaları + yuva dolgusu; az japon yapıştırıcısı.
- **26-1:** kafa arkası plakası buradan çıkarıldı.
- **26-2:** tarak yerine yuva dolgusu; tahta kafanın altına kadar.
- **27-P:** tahta kafanın altına kadar.
- **Yeni kart 27-K:** kafa arkası plakası, perde düzlemeden sonra. Burgu boynu ve kalem çizgileriyle hizalanıyor.
- **27-1:** önce plaka kuru olmalı; sonda orta çizgi ve sap yanındaki lazer yanığı siliniyor.
- **Takvim:** Salı ve Çarşamba satırları ile kayma notu.

**Alışveriş listesi:**
- Kavela "kesimden önce" (~25 cm).
- Sap tahtası ölçüsü.
- Tel bastırıcı satırı ve toplamlar +100 TL.
- Askı pimi notu.

**Sonraya kalanlar (montajdan önce):**
- Sargı sayısı (3.3) ve eğim kuralı (3.5).
- Eşik+1.5 / +2.0 (3.4) ve düğüm cebi (3.6).
- Boya kuruması ve vernik (3.7, 3.8).
- Manyetik kapak ölçüsü ve matkap bayrakları (3.9, 3.10).
- Piezo oyuğu (3.12).
- Yan noktalar (5.5) ve pim uçları (5.4).

Bunlar montaj kartlarında (31-x), pleksi kesiminden önce yapılacak.

## Hüküm

Kesim dosyaları sağlam:
- 43 kontrolün hepsi geçiyor.
- Üreteç, commit'teki dosyaları birebir yeniden üretiyor.
- DXF ve SVG yapısı temiz.
- Perde konumları 0,005 mm hassas.

Kontrplak parçalarında geometrik bir engel yok. Yarın deneme kartıyla başlanabilir.

Sorunlar parçalarda değil, **kılavuzdaki sıralarda ve montajda**:
- Perde basma ve klavye yapıştırma kartlarında üç çarpışma var (2. bölüm).
- Sıfır perdede A ve D telleri zayıf oturuyor (3.1).
- Lazer katman modu hiçbir yerde yazmıyor (1.1).

---

## 1. Yarın, kesimden önce

| # | Ne | Neden |
|---|---|---|
| 1 | **Mavi katman: LightBurn'de *Line*, RDWorks'te *Cut* modu, düşük güç. Asla *Fill* ya da *Scan* değil.** | Kapalı mavi çizgiler (durma çizgisi, resim alanı çerçeveleri, daireler) Fill/Scan'de **içi dolu yakılır**: A'nın ön yüzü ve resim alanları gider. Kılavuzda ve raporda yazmıyor; atölyedeki kişiye özellikle söyle. |
| 2 | **Kazıma çok hafif:** tırnağa takılmayan kahverengi çizgi (~0,05–0,1 mm). | Kart 24-2/3'teki "0,2 mm'yi geçmesin" fazla. Bazı çizgiler doğal kalan sap ve kafa arkasında, bazıları şeker elmanın altında kalıyor (5.1, 5.2). |
| 3 | **Deneme dosyasını ayrı bir yedek plakada kes.** Levha 2'nin plakasını kullanma; 15/16 da değil, kalınlığı 5,8 civarında olan birini seç. | İki dosyanın aynı başlangıç noktasını tutturması en riskli adım. 14 yedek plaka var, bu adım tamamen ortadan kalkar. |
| 4 | **Plakayı metreyle ölç**, iki kenarı da. | Levha 1'de parçalar damar yönünde 748 mm'ye uzanıyor. `[levha] olculdu = false`. |
| 5 | **6 mm kavela al, yanında götür.** | Henüz alınmadı. Deneme kartındaki KAVELA delikleri onsuz seçilemez. Alamazsan 5,80 çizim kalsın (bitmiş delik 6,0); kalın gelen kavelayı zımparayla incelt. |
| 6 | `levha1` ve `levha2` plaka numaralarını yaz. | İkisi de 0. Levha 1 için en düz plakayı seç (adaylar 5, 2, 11). |
| 7 | **Klavye lazerden çıkar çıkmaz üst yüzüne kurşun kalemle ok çiz.** Deneme kartında perdeyi de üst yüzden dene. | Klavyede kazıma yok, iki yüzü aynı. Yuva V şeklinde (üstte geniş): perde hangi yüzden denendiyse o yüzden takılmalı. |
| 8 | **Jak kılavuzu parçalarına kesilir kesilmez kalemle numara ve "ÜST" yaz** (1, 2, 3a, 3b, 4). | Üstlerinde kazıma yok. Kuyruk tam simetrik değil (0,4–0,9 mm fark): ters takılan parça kuyruğa oturmaz. |
| 9 | **Klavyeyle aynı plakadan bir "yuva dolgusu" kes:** 37 × 3,0 mm, düz kontrplak şerit. Ya üreteçe eklenir ya da yarın elle çizilip kesilir. | Tarak yuvasına konup klavye yüzeyiyle aynı hizada kalır. Perde basma ve klavye yapıştırma bununla çarpışmasız olur (2. bölüm). Pleksi tarak o günlerde elde olmayacak. |
| 10 | Burgunun **pul kalınlığını, altıgen yüksekliğini ve mil yarığının derinliğini** kumpasla ölç. | Üçü de üretici çiziminden. Levhaları etkilemiyor, ama milde sargı yerini (şimdi 5,7 mm) ve sıfır perdedeki açıyı (3.1) bunlar belirliyor. |
| 11 | Perde **taç yüksekliğini** deneme kartındaki perdede ölç. | Taç genişliği ölçüldü (2,67 mm), takoz1 pencereleri 3,37 mm oldu. Yükseklik eşikleri ve sıfır perde açısını etkiliyor. |

**Kesim sırasında:**

- **Plakayı tablaya düz bastır.** Kesim yolunun dışındaki köşelere ağırlık koy. Eğik plakada odak kayar, kesim yer yer yarım kalır.
- **Kesim bitince plakayı oynatma.** Önce parçaların düştüğüne bak. Düşmeyen varsa aynı başlangıç noktasıyla kırmızı katmanı bir kez daha çalıştır.
- **Pleksi:** Alındıysa kalınlığını ölç ve yaz; klavyedeki tarak yuvası buna göre çiziliyor. Alınmadıysa 3,0 kalsın. Tarak montajda bir damla yapıştırıcıyla sabitlenir, kalın gelirse yuva eğeyle açılır. Dikkat: sıfır perde yuvasıyla arasında 3,1 mm duvar var.
- **RDWorks DXF'i açmazsa** (dosyalar R2010): SVG'yi dene. O da olmazsa R12 DXF üretirim.

**Sıra:**

1. 15/16 numaralı plakada güç ve hız ayarı.
2. Deneme dosyası, ayrı yedek plakada.
3. Ölç, yaz, dosyaları dizüstünde yeniden üret.
4. Burgu 3 kat denemesi (kart 24-2/8).
5. Levha 2.
6. Levha 1.

**Yanında olsun:**
- dizüstü (`.venv` ile), USB'de `cut/` (SVG ve DXF)
- kumpas, metre
- bir burgu, perde teli artığı, M5 çubuk parçası, 6 mm kavela
- ağırlıklar, kurşun kalem, kâğıt bant

---

## 2. Yapıştırma ve perde günleri: kılavuzdaki çarpışmalar

### 2.1 Perde basma (kart 25-4)

- **Uzun kavelalar pres takozuna çarpıyor.** Adım 4, nokta deliklerine kavela koyduruyor. 12 mm'lik kavela gevşek klavyede (5,82 mm) 6,18 mm yukarı taşar. 20 mm genişliğindeki pres takozu 12 perdede (2–9 ve 14–17) bu kavelalara biner, perdeye basamaz.
  - **Çözüm:** Basarken sadece **1 kat boyunda** (klavyeyle hizalı) kavela parçaları kullan. Kavela şablonunun sağdaki deliklerinden 6 tane fazladan kes.
- **Tarak pres takozuna çarpıyor.** Tarak ya da deneme eşiği klavyeden 4,2–4,9 mm taşar; sıfır perdeyi basarken takoza çarpar.
  - **Çözüm:** Yuvaya tarak yerine kontrplak yuva dolgusunu koy (1.9).
- **Japon yapıştırıcısı alta akabilir.** Perde yuvaları boydan boya kesik. İnce japon yapıştırıcısı yuvadan aşağı akıp klavyeyi alttaki tahtaya yapıştırabilir, ya da yapışma yüzünde sert tümsek bırakabilir.
  - **Çözüm:** Klavyenin **altına da** pişirme kâğıdı ser. Yapıştırıcıyı az kullan.

### 2.2 Klavye yapıştırma (kart 26-2)

Takoz1 tarak yuvasının üstünü tamamen örtüyor. Yuvada tarak ya da deneme eşiği varken takoz 4–5 mm havada kalır ve klavyenin sıfır perde ucu yapışmaz.

**Çözüm:** Yuvaya kâğıda sarılı **kontrplak yuva dolgusu** koy; klavyeyle aynı hizada olduğu için takoz düz basar. Takoza pencere açmaya gerek kalmaz.

### 2.3 Kafa arkası plakasını sonra yapıştır

Plaka şu an kart 26-1'de yapıştırılıyor, yani klavye yapıştırma ve perde düzlemeden önce. Sonra kafa B'nin arkasından 5,82 mm aşağı sarkar ve sapın altındaki düz tahta en fazla **34 cm** olabilir (topuktan plakaya kadar).

**Çözüm:** Plakayı **kart 27-P'den (perde düzleme) sonra, 27-1'den (sap oyma) önce** yapıştır. Böylece klavye yapıştırılırken ve perdeler düzlenirken sap da kafa da boydan boya düz tahtaya yaslanır.

Plakayı yapıştırırken iki burgunun boynunu streç filme sarıp deliklerden geçir ve hizalama pimi olarak kullan.

### 2.4 Düz tahtanın ölçüsü

Tahta topuktan itibaren sapı desteklemek için **en fazla ~4 cm geniş** olmalı. Bas tarafındaki boynuzun iç kenarı, x=230'da merkezden 22,7 mm uzakta.

Alışveriş listesinde sadece "40+ cm uzun" yazıyor, eni yazmıyor. Plaka sonradan yapıştırılırsa tahta ~49 cm (kafanın ucuna kadar) uzun olabilir.

### 2.5 Gövde yapıştırmada tutkalın açık süresi (kart 25-1)

Beş kat, dört tutkal yüzeyi, ~1.900 cm². PVA'nın açık süresi 5–15 dakika ve tek kişiye yetmeyebilir.

Mini gövdeyi kronometreyle yapıştır. Dört yüzey 3 dakikayı geçtiyse gerçek gövdede iki yol var:
- iki aşamada yapıştırırız, ya da
- yardımcı + rulo kullanırsın.

---

## 3. Montajdan önce: çalınabilirlik

### 3.1 Sıfır perdede A ve D telleri zayıf oturuyor (en önemli bulgu)

Tel, sıfır perdenin tepesinden en alt sargıya iniyor. En alt sargı burcun üstüne kadar inebilir: kafa yüzünden 3,7 mm (çizimden; madde 1.10'da ölçülecek).

Sıfır perdedeki bastırma açıları:

| Tel | Açı (taç 1,3 mm) | Açı (taç 1,0 mm) |
|---|---|---|
| E | 2,4° | 2,1° |
| A | **1,0°** | **0,85°** |
| D | **1,3°** | **1,1°** |
| G | 2,9° | 2,6° |

**Tarak teli aşağı tutamaz.** Yuvaların üstü açık; tel tarağın üstünden düz geçiyor. Rapordaki "tel sıfır perdeye bastırır" cümlesi bu geometride doğru değil.

**Risk:** Açık A ve D telinde, sert çalınca sıfır perdede cızırtı ve kısa sustain.

**Çözüm:** A ve D için bir **tel bastırıcı (string tree)**.
- **Yeri:** sıfır perdeden ~20 mm geride, orta çizgide. Ø14 bir başlık burada yalnızca A ve D'ye değer.
- **Seçenek a:** gitarparca'dan Fender tipi, ~100 TL.
- **Seçenek b:** pleksiden lazerle. Ø14 başlık + iki Ø8 ara pul (~6 mm yükseklik) + 3 × 16–20 vida.
- **Ters çevirme:** ortada durduğu için ters çevirince de çalışır.
- **Sonuç:** sıfır perdede ~6–10°.

### 3.2 Tel ve burgu milinin yarığı

Yarık 2,35 mm. Tahmini tel çapları: E 3,2, A 2,8, D 2,4.

Teller gelince dene. Gergin tel biraz incelir; yine de girmezse:
- yarığı iğne eğeyle telin çapına göre aç, burgular dışarıdayken, ya da
- teli milin etrafına sar, ucunu ilk sargının altına sıkıştır.

### 3.3 Sargı sayısı (kart 31-4)

Kart "3–4 tur" diyor. Milde 5,7 mm yer var: E 1,8, A 2,0, D 2,4, G 2,9 tur.

Kauçuk tel akort edilirken uzar ve mile 1,5–2,5 tur daha sarılır. Sargıların üst üste binmesi sorun değil; önemli olan en alt sargının burcun üstüne inmesi. Teli takmadan önce elle iyice esnet (ön germe).

### 3.4 Eşik seti

Şu an aksiyon 2,5–3,5 mm. Kauçuk telli U-bass sahipleri ~4 mm'ye kadar çıkabildiğini yazıyor.

Pleksi kesiminde **eşik+1.5** ve **eşik+2.0** de çıksın (aksiyon 3,75 ve 4,0 mm).

### 3.5 Eğim çifti kuralı (kart 31-4, madde 8)

Teller ±22,5'te, plakadaki eğim sayısı ise yuvanın uçlarında ölçülüyor. ±4 plaka E ile G arasını sadece 2,9 mm (~10 sent) düzeltiyor.

Kural "fark × 0,3" değil, **"fark × 0,4"** olmalı.

### 3.6 Tel ucu ve düğüm cebi

Köprüdeki düğüm cebi 7,5 × 6 mm. Teller gelince ucunda top ya da boncuk var mı bak. Yoksa düğüm büyük olabilir; o zaman cebi pleksi kesiminden önce büyütürüz.

### 3.7 Boya kuruması

Vernikten sonra **en az 3 gün, ideali 1 hafta** bekle. Takvimde Cuma vernik atılıp Cumartesi köprü işkenceyle tutuluyor; bu, bez ve işkence izi demek. Köprüyü tutarken araya mantar ya da keçe koy.

### 3.8 Sap ve kafa arkası için vernik

Kurumayan "gıdaya uygun yağ" yerine, resim alanları için alınacak **su bazlı mat verniği** kullan. 2–3 ince kat sür, katlar arasında 400 zımpara.

### 3.9 Manyetik kapakların yeri (kart 31-5)

Kartta kapakların yeri kuyruk ucundan ölçülüyor. O aşamada kuyruk yuvarlatılmış, ortada köprü ve teller var; cetvel düz yatmaz.

Bunun yerine **klavyenin gövdedeki düz ucundan** kumpasla ölç:

| Kapak | Sapa bakan kenarı, klavye ucundan |
|---|---|
| Manyetik kapağı 2 | 45,8 mm |
| Manyetik kapağı 1 | 99,8 mm |

### 3.10 Matkap derinlik bayrakları

- **Arka kapak vidaları** (3 × 12): 2 mm öncü delikte ~12 mm'de bant bayrak.
- **Manyetik kapak vidaları** (2,5 × 8): 8 mm'de bant bayrak. Kapak 1'in vidası pil cebinin üstündeki tek kat A'ya giriyor.

### 3.11 Kauçuk tel sürtünmesi

- Sıfır perdeye, tarak yuvalarına ve tel bastırıcıya kurşun kalem grafiti sür.
- T plakasındaki tel yarıklarının ön üst kenarını ve eşiğin tepesini 400 ile hafifçe yuvarla.

### 3.12 Piezo (sonra)

Eşiğin G ucunun alt köşesine küçük bir oyuk aç (~5 × 1,5 mm). Şeridin kablo çıkışındaki kalınlık eşiği kaldırmasın.

---

## 4. Burgu ve kafa

- **Kulak vidası yerleri:** Kafa arkası plakasına, kulak vidası yerlerine küçük birer nokta kazınabilir (kulağın altında kalır). Kutular eksene paralel oturur; A ile D kutuları arası 1,6 mm.
  - Bu isteğe bağlı. Kulak deliğinin yeri modelden tahmin; delmeyi yine burgu yerindeyken yap.
- **Kafada A ve B hizası:** Pimler gövdede toplanmış, kafa 500 mm uzakta. Kuru denemede bir burgunun boynunu B'den A'ya geçirip kafayı hizala.

---

## 5. Usta detayları (görünüş)

### 5.1 Doğal kalan yüzeylerde kazıma izi

- **Kafanın arkası:** "KAFA ARKA" yazısı ve "2" dairesi.
- **Sapın arkası:** iki "2" dairesi ve orta çizgi.

Hepsi vernikli huşta kalıcı görünür.

**Öneri:**
- Yazı ve daireleri taralı, oyulacak bölgeye taşıyalım.
- Orta çizgiyi kart 27-1'in sonunda 180 ile boydan boya silmek için bir adım ekleyelim.

### 5.2 Boyanacak yüzlerdeki numaralar

A'daki numaralar ve 1. kattaki "1 ARKA" yazısı şeker elmanın altında hayalet gibi görünebilir.

- Kazımayı hafif tut (1.2).
- Astardan önce takozla 180 → 240 zımparala.

### 5.3 Sap yanlarında lazer yanığı

A'nın üst kenarındaki yanık oymada alınmıyor. Kart 27-1'e eklenmeli: sapın yanlarını düz takozla, boyuna 120 → 180.

### 5.4 Arka yüzdeki pim uçları

Arka yüzdeki 3 pim ucu boyanın altında. Zımparadan sonra her uca bir damla ince japon yapıştırıcısı (uç damarı mühürler), kuruyunca 240.

### 5.5 Yan noktalar

Kılavuzda kartı yok. Basçı klavyenin kenarına bakar. Klavye kenarının ortasına 2 mm × 3 mm delik açılır, kürdan yapıştırılır. Ters çevirme ihtimali için iki kenara da.

### 5.6 Kodda iki küçük şey

- **Kerf kontrolü yok.** Biri deliği ölçerse kerf eksi çıkar ve bütün parçalar küçülür. `0,05 ≤ kerf ≤ 0,5` kontrolü eklenmeli.
- **Tel–burgu açıklığı kontrolü** mil yarıçapını 5,9 mm alıyor (gerçeği 4,5). Rapor 2,1 ve 2,2 mm diyor, gerçek açıklık 3,5 mm. Zararsız, sadece yanlış sayı.

### 5.7 Takvim

Kılavuzdaki gün başlıkları eskidi. Kart numaraları sırayla takip edilebilir.

---

## 6. İkinci incelemede katılmadıklarım

- **"Burguyu yanlamasına sadece B tutuyor, plaka delikleri bol olmasın."**
  - Asıl tutan, burcun sıkma kuvvetiyle kutunun plakaya sürtünmesi. Kauçuk telin ~60 N'luk çekişi için B'deki 5,8 mm de yeter.
  - Hizalama fikri iyi; 2.3'e alındı.
  - Delikleri sıfır bolluğa indirmek, hizalama kaçarsa burgunun girmemesi demek. 0,6 kalabilir.
- **"Kafa arkasını yapıştırdıktan sonra 1,5–2 mm zımparala, sargı yeri artsın."** Katılmıyorum.
  - Doğal kalacak kafa arkasında dış kaplamayı (~1 mm) geçip çapraz katı açar.
  - Elde düz tutmak zor; kutular eğri oturur.
  - Sargı yeri azlığı ön germe ve üst üste sargıyla yönetilir.
- **"E yarığını 2,8–3,0 mm'ye aç."** Bu, 3,2 mm'lik telden dar. Ölçüyü gerçek tellerle belirle.
- **Deneme kartını levha 2'nin köşesinde kesmek.** Ayrı yedek plaka daha güvenli (1.3).
- **"Kazıma ≤ 0,2 mm".** Doğal yüzeyler için fazla; ≤ 0,1 (1.2).
- **İkinci incelemede olmayanlar:**
  - lazer katman modu (1.1)
  - sıfır perde açısı (3.1)
  - kavelanın alınmamış olması (1.5)
  - doğal yüzeydeki izler (5.1)

---

## 7. Doğruladıklarım (sorun yok)

- **Perdeler ve skala:** Perde konumları eşit temperamana 0,005 mm uyuyor. Skala 508 mm, eşik 0'da.
- **Oktav aralığı:** Köprü −10 … +1,3 mm oynuyor. 12. perdede 34 sente kadar tizliği düzeltir. "10 sent ≈ 3 mm" doğru.
- **Burgular:**
  - Kutular kafaya sığıyor; en dar yer A ile D arası, 1,6 mm.
  - Burç payı +3,1 mm, tahmini diş tutuşu ~5,6 mm.
  - Kutular rampanın bitişinden 6,8 mm sonra başlıyor.
- **Ağırlık ve denge:**
  - Ağırlık ~1,56 kg, elektronikle ~1,64 kg.
  - Ağırlık merkezi kuyruktan ~290 mm, askı pimi 351 mm'de. Askıda sap düşmez.
- **Sap:** Kauçuk tel gerginliğiyle tahmini ~0,4 mm yay yapar, sorun değil.
- **Perde uçları:** E teli 20. perdede perde ucundan 2,6 mm içeride.
- **Dosyalar:**
  - DXF birimi mm.
  - Katmanlar mavi, mor, kırmızı.
  - Kesim yolları kapalı (tek açık yol deneme kartındaki "çizgi" yuvası, bilerek).
  - Çift çizgi yok.
- **Lazer süresi (tahmini):** levha 1 ~25 dk, levha 2 ~16 dk, deneme ~8 dk. Üstüne ayar ve ölçüm süresi ekle.
