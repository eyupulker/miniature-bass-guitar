# Kesim dosyaları · rapor

Üretildi: `tools/cutfiles.py` · el: **solak** · isim: **(yok, şablon üretilmedi)**

## ⚠️ Tahmini değerler

Bu bölümler henüz ölçülmedi (`olcumler.toml` içinde `olculdu = false`). Dosyalar bu tahminlerle üretildi; **ölçmeden son kesimi yapma.** Deneme dosyaları (`00-…`) tahminle de kesilebilir.

- `levha`, `pleksi`, `lazer_kontrplak`, `lazer_pleksi`, `teller`, `perde_teli`, `cubuk`, `kavela`

## Lazer ayarı

| Renk | Ne | Sıra |
|---|---|---|
| 🔵 mavi `#0000FF` | kazıma çizgisi (yazı, durma çizgisi, tarama): **çizgi modu** (LightBurn *Line*, RDWorks *Cut*), **düşük güç, kesmeden** | 1 |
| 🟣 mor `#FF00FF` | iç kesimler (delik, yuva, kanal) | 2 |
| 🔴 kırmızı `#FF0000` | dış kesim (parçanın kenarı) | 3, en son |

⚠️ **Mavi katmanı *Fill* ya da *Scan* (tarama/doldurma) moduna alma.** Kapalı mavi çizgilerin (durma çizgisi, resim alanı çerçeveleri, daireler) içi dolu yakılır; A'nın ön yüzü ve resim alanları gider. Kazıma tırnağa takılmayan, kahverengi bir çizgi olsun (~0,05–0,1 mm): bazı çizgiler sapın ve kafanın vernikli arka yüzünde kalıyor, sonunda zımparayla silinecek.

Her dosyanın SVG ve DXF hali var, ikisi de aynı. RDWorks DXF'i, LightBurn ikisini de rahat açar. Program DXF'i açmazsa önce SVG'yi, o da olmazsa `cut/r12/` içindeki eski biçim (R12) DXF'i dene. Ölçek **mm, 1:1**. İçeri alınca bir parçanın ölçüsünü kumpasla kontrol et (örneğin deneme kartı 175 × 110 mm).

**Levha çerçevesi:** her dosyanın sol üst ve sağ alt köşesinde küçük birer artı var. **Deneme dosyasını (`00-deneme-kontrplak`) ayrı bir yedek plakada kes**, levha 2'nin plakasında değil: böylece iki dosyanın başlangıç noktasını tutturmak gerekmez. Plakayı tablaya düz bastır (kesim yolunun dışındaki köşelere ağırlık). **Kesim bitince plakayı oynatma:** önce parçaların düştüğüne bak, düşmeyen varsa aynı başlangıç noktasıyla kırmızı katmanı bir kez daha çalıştır.

Kullanılan kerf: kontrplak **0.20 mm**, pleksi **0.15 mm**. Parçalar bu kadar büyük çizildi, delikler bu kadar küçük.

## Dosyalar ve kesim sırası

### `10-kontrplak-1` · Kontrplak levha 1 (76 × 76 cm, damar yatay)

![10-kontrplak-1](10-kontrplak-1.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| A | 1 | ön katman: gövde + sap + kafa, tek parça | kazıma yüzü yukarı = ön |
| B | 1 | ikinci katman: sap arkası, yüzü ARKAYA bakar | kazıma yüzü yukarı = gitarın ARKASI |
| 3 | 1 | gövde katmanı 3, yazılı yüz öne (sapa) bakar | kazıma yüzü yukarı = ön |
| klavye | 1 | klavye: 21 perde yuvası, tarak yuvası, 9 nokta | — |
| takoz1 | 1 | perdeli klavyeyi yapıştırma takozu (perde yuvalı) | kazıma yüzü yukarı = ön |
| takoz2 | 1 | perdeli klavyeyi yapıştırma takozu (düz) | kazıma yüzü yukarı = ön |
| kafa-arkası | 1 | kafanın arkasına 3. kat: burgu burcu ancak 3 kat kalınlığı sıkar. Yazılı yüz ARKAYA, taralı uç sapa | kazıma yüzü yukarı = gitarın ARKASI |
| yuva-dolgusu | 2 | tarak yuvasına geçici dolgu (klavyeyle aynı hizada): perde basarken ve klavyeyi yapıştırırken, pişirme kâğıdına sarılı | — |

### `11-kontrplak-2` · Kontrplak levha 2 (76 × 76 cm, damar yatay)

![11-kontrplak-2](11-kontrplak-2.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| 1 | 1 | arka katman, kazıma yüzü ARKAYA bakar | kazıma yüzü yukarı = gitarın ARKASI |
| 2 | 1 | gövde katmanı 2, yazılı yüz öne (sapa) bakar | kazıma yüzü yukarı = ön |
| köprü-şablonu | 1 | köprüyü ortalar; çentik klavyenin ucuna oturur | kazıma yüzü yukarı = ön |
| jak-kılavuzu-1 | 1 | SONRA: bas sırtüstü, arka kapak sökülü; 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön |
| jak-kılavuzu-2 | 1 | SONRA: bas sırtüstü, arka kapak sökülü; 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön |
| jak-kılavuzu-4 | 1 | SONRA: bas sırtüstü, arka kapak sökülü; 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön |
| düğme-deliği-kılavuzu | 1 | SONRA: elektronikle. Pencere köprü tarafı manyetik kapağına oturur | kazıma yüzü yukarı = ön |
| R6 | 1 | 6 mm yuvarlatma mastarı | kazıma yüzü yukarı = ön |
| R3 | 1 | 3 mm yuvarlatma mastarı | kazıma yüzü yukarı = ön |
| zımpara-takozu-1 | 2 | ikişer kat yapıştır | — |
| zımpara-takozu-2 | 2 | ikişer kat yapıştır | — |
| N3 | 1 | sap mastarı, 3. perdede | kazıma yüzü yukarı = ön |
| N7 | 1 | sap mastarı, 7. perdede | kazıma yüzü yukarı = ön |
| N12 | 1 | sap mastarı, 12. perdede | kazıma yüzü yukarı = ön |
| jak-kılavuzu-3a | 1 | SONRA: bas sırtüstü, arka kapak sökülü; 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön |
| jak-kılavuzu-3b | 1 | SONRA: bas sırtüstü, arka kapak sökülü; 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön |
| kavela-şablonu-alt | 1 | kavela kesme şablonu, dolu taban | kazıma yüzü yukarı = ön |
| kavela-şablonu-orta | 1 | soldaki 2 delik (alt → orta → üst) | — |
| kavela-şablonu-üst | 1 | 4 delik: soldakiler 2 kat (12 mm), sağdakiler 1 kat (6 mm) derin | — |
| zımpara-takozu-3 | 2 | ikişer kat yapıştır | — |
| zımpara-takozu-4 | 2 | ikişer kat yapıştır | — |
| perde-terazisi-60 | 1 | üç perdeye birden değen düz kenar | kazıma yüzü yukarı = ön |
| perde-pres-takozu | 3 | 3 katı üst üste yapıştır; perdeyi boydan boya tek seferde bastırır | kazıma yüzü yukarı = ön |
| düğme-1 | 2 | ses düğmesi alt katı; 3 mm öncü delik, pot miline göre büyütülür | — |
| düğme-2 | 2 | ses düğmesi alt katı; 3 mm öncü delik, pot miline göre büyütülür | — |
| düğme-3 | 2 | ses düğmesi üstü: işaret çizgisi, kenarı halkaya kadar yuvarla | kazıma yüzü yukarı = ön |
| perde-terazisi-30 | 1 | üç perdeye birden değen düz kenar | kazıma yüzü yukarı = ön |

### `00-deneme-kontrplak` · DENEME: ayrı bir yedek plakada kes, levha 2'de değil (önce bu)

![00-deneme-kontrplak](00-deneme-kontrplak.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| deneme-kartı | 1 | kerf (düşen 20 mm kare), perde yuvası, kavela, çubuk ve kazıma denemesi | kazıma yüzü yukarı = ön |
| mini-gövde-1 | 1 | boya ve yuvarlatma denemesi, 5 kat | kazıma yüzü yukarı = gitarın ARKASI |
| mini-gövde-2 | 1 | boya ve yuvarlatma denemesi, 5 kat | — |
| mini-gövde-3 | 1 | boya ve yuvarlatma denemesi, 5 kat | — |
| mini-gövde-4 | 1 | boya ve yuvarlatma denemesi, 5 kat | — |
| mini-gövde-5 | 1 | boya ve yuvarlatma denemesi, 5 kat | kazıma yüzü yukarı = ön |
| deneme-sap-A | 1 | 10 cm sap örneği, A katmanı | — |
| deneme-sap-klavye | 1 | 10 cm sap örneği, klavye | — |
| deneme-sap-B | 1 | 10 cm sap örneği, B katmanı (yüzü arkaya) | kazıma yüzü yukarı = gitarın ARKASI |
| burgu-şeridi | 2 | deneme kartının BURGU delikleriyle aynı: kart + 2 şerit = burgu yerindeki kafa (3 kat), burç sıkıyor mu diye | — |

### `20-pleksi` · Pleksi 3 mm siyah döküm (50 × 35 cm)

![20-pleksi](20-pleksi.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| arka-kapak | 1 | elektronik boşluğunun arka kapağı; yazılı yüz içe | — |
| köprü-taban | 1 | köprü alt plakası; telin kablosu için yarık | yazı alt yüzde kalır |
| köprü-K-4 | 1 | düğüm katı, eğim -4 mm (G ucu 4 mm geride) | yazı alt yüzde kalır |
| köprü-T-4 | 1 | üst kat, eğim -4 mm (G ucu 4 mm geride) | yazı alt yüzde kalır |
| köprü-K-2 | 1 | düğüm katı, eğim -2 mm (G ucu 2 mm geride) | yazı alt yüzde kalır |
| köprü-T-2 | 1 | üst kat, eğim -2 mm (G ucu 2 mm geride) | yazı alt yüzde kalır |
| köprü-K0 | 1 | düğüm katı, düz | yazı alt yüzde kalır |
| köprü-T0 | 1 | üst kat, düz | yazı alt yüzde kalır |
| köprü-K+2 | 1 | düğüm katı, eğim +2 mm (E ucu 2 mm geride) | yazı alt yüzde kalır |
| köprü-T+2 | 1 | üst kat, eğim +2 mm (E ucu 2 mm geride) | yazı alt yüzde kalır |
| köprü-K+4 | 1 | düğüm katı, eğim +4 mm (E ucu 4 mm geride) | yazı alt yüzde kalır |
| köprü-T+4 | 1 | üst kat, eğim +4 mm (E ucu 4 mm geride) | yazı alt yüzde kalır |
| manyetik-kapağı-1 | 1 | süs kapağı, kazınmış manyetik başları | — |
| manyetik-kapağı-2 | 1 | süs kapağı, kazınmış manyetik başları | — |
| eşik+1.0 | 1 | alt eşik, 12. perdede ~3.50 mm aksiyon | — |
| eşik+0.5 | 1 | alt eşik, 12. perdede ~3.25 mm aksiyon | — |
| tarak | 1 | sıfır perdenin arkasındaki tarak | — |
| tarak-yedek | 1 | yedek tarak, ters sıralı (asıl tarak ters çevrilince de aynı işi görür) | — |
| eşik+0.0 | 1 | alt eşik, 12. perdede ~3.00 mm aksiyon | — |
| eşik-0.5 | 1 | alt eşik, 12. perdede ~2.75 mm aksiyon | — |
| eşik-1.0 | 1 | alt eşik, 12. perdede ~2.50 mm aksiyon | — |

### `00-deneme-pleksi` · DENEME: pleksinin sağ alt köşesi (önce bu)

![00-deneme-pleksi](00-deneme-pleksi.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| deneme-pleksi | 1 | pleksi kerf, eşik yuvası, vida, tarak denemesi | — |
| deneme-eşik | 1 | eşik yuvası denemesi için şerit | — |

### `30-maske` · Maske: kâğıt bant, pişirme kâğıdının üstünde

![30-maske](30-maske.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| perde-arası-maskeler | 1 | 21 parça, sırayla dizili: en büyüğü sıfır perde ile 1. perde arası; perde düzlemede klavyeyi korur | — |
| maske-A | 1 | resim alanı A maskesi; kazınmış çizgiye oturt | — |
| maske-B | 1 | resim alanı B maskesi; kazınmış çizgiye oturt | — |
| maske-deneme | 1 | mini gövdedeki elips | — |
| harf-deneme | 1 | harf şablonu denemesi | — |

## Sayılar

- Kontrplak 5.82 mm → gövde 29.1 mm, sap derinliği 17.5 mm (klavye dahil, perdesiz), kafa 11.6 mm, burgu yerinde kafa arkası plakasıyla 17.5 mm.
- Sap çubukları: **2 × 345 mm** kes (kanal 346 mm), çap 5.0 mm, merkezleri sap ekseninden ±11 mm.
- Kavela: gövde pimi 3 × 28 mm (kumpasla işaretle); klavye noktası 6 × 12 mm (A'ya da girer) + 2 × 6 mm (12. perde, sadece klavye) + 6 × 6 mm geçici (perde basarken nokta deliklerine, kart 25-4). Nokta parçalarını kavela şablonu verir.
- Tarak telleri yana dizer; yuvalarının üstü açık, teli aşağı tutmaz. Teli sıfır perdeye burgudaki en alt sargı bastırır (sargılar aşağı doğru, burcun üstüne kadar). Bastırma açısı: E 2.4°, A 1.0°, D 1.3°, G 2.9°. A ve D için tel bastırıcı (string tree): sıfır perdeden ~20 mm geride, orta çizgide.
- Köprü ayar aralığı: kuyruğa doğru 10 mm, sapa doğru 1.3 mm (şablondaki çentikler).
- Burgu deliği: 13.9 mm.
- Eşik yüksekliği (aksiyon 3.00 mm için): 10.72 mm. Set: ±0,5 ve ±1,0 mm, yani 12. perdede ±0,25 ve ±0,5 mm.
- Tel altı yüksekliği eşikte 42.2 mm (gövde üstünden 13.1 mm).
- Köprü plakaları vidalarla tutulur, yapıştırılmaz. Eğim seti −4…+4 mm (E ucu G ucuna göre geride).
- Klavye 363 mm, sıfır perde ile tarak yuvası arası 3.5 mm.

### Perde boyları (yuva boyu = perde teli boyu)

| Perde | Sıfırdan uzaklık (mm) | Tel boyu (mm) |
|---|---|---|
| 0 | 0.00 | 38.0 |
| 1 | 28.51 | 39.0 |
| 2 | 55.42 | 39.8 |
| 3 | 80.82 | 40.7 |
| 4 | 104.80 | 41.5 |
| 5 | 127.43 | 42.3 |
| 6 | 148.79 | 43.0 |
| 7 | 168.95 | 43.6 |
| 8 | 187.98 | 44.3 |
| 9 | 205.94 | 44.9 |
| 10 | 222.89 | 45.4 |
| 11 | 238.90 | 46.0 |
| 12 | 254.00 | 46.5 |
| 13 | 268.26 | 46.9 |
| 14 | 281.71 | 47.4 |
| 15 | 294.41 | 47.8 |
| 16 | 306.40 | 48.2 |
| 17 | 317.72 | 48.6 |
| 18 | 328.39 | 49.0 |
| 19 | 338.48 | 49.3 |
| 20 | 347.99 | 49.6 |

## Kontroller

- ✅ Ø24'e kadar pot arka açıklıktan dik girer (açıklık düğme cebinin üstünde)
- ✅ jakın iç somunu (Ø18) arka kapak vida desteklerine çarpmaz: en yakın vida 15.4 mm
- ✅ tel ucu (6 mm) köprüdeki düğüm cebine sığar (cep 6 mm: taban + düğüm katı); sığmazsa üst kat düğümün üstünde kasılır ve çatlar
- ✅ tarak duvarı en kalın telin ortasının 2.3 mm üstüne çıkıyor (en az 1,5)
- ✅ E teli 20. perdede perde ucundan 2.6 mm içeride (uç 0,5 mm yuvarlatılınca; en az 1,5)
- ✅ takoz1'de 1,2 mm'den ince şerit yok (0.0 mm²)
- ✅ deneme sapında 2 nokta pimi, kenarda yarım delik yok
- ✅ A ve B katmanlarının çizimi geçerli
- ✅ 1. kattaki "1 ARKA" yazısı ve "1" dairesi arka kapağın altında kalıyor
- ✅ elektronik boşluğu ile gövde kenarı arası en az 11.9 mm
- ✅ pim 1 (önden x=35, y=26) boşluklara en az 3 mm uzak
- ✅ pim 2 (önden x=85, y=20) boşluklara en az 3 mm uzak
- ✅ pim 3 (önden x=140, y=-20) boşluklara en az 3 mm uzak
- ✅ pim 1 köprünün −10…+1.3 mm aralığının her yerinde köprünün altında
- ✅ kablo yarığı köprünün −10…+1.3 mm aralığında örtülü
- ✅ köprü −10 mm'deyken köşeleri kenar yuvarlatmasına 5 mm² biniyor (−8'e kadar 0)
- ✅ köprü vidaları B'de dolu tahtaya giriyor
- ✅ arka kapak vidaları: pleksi kenarına 2.7 mm, açıklığa 3.0 mm et kalıyor
- ✅ arka kapak vidaları 2. katta dolu tahtaya giriyor
- ✅ arka kapak yuvarlatma bölgesinin içinde, düz yüzde oturuyor
- ✅ 9V pil arka açıklıktan giriyor ve B cebine oturuyor
- ✅ pil derinliği 23.3 mm (pil 17,5 mm)
- ✅ düğme altında B cebi var: üst kalınlık sadece A, 5.8 mm
- ✅ manyetik kapağı 1 vidası pime 8.2 mm uzak
- ✅ manyetik kapağı 1 vidası pime 48.2 mm uzak
- ✅ manyetik kapağı 2 vidası pime 47.8 mm uzak
- ✅ manyetik kapağı 2 vidası pime 7.8 mm uzak
- ✅ çubuk 5 mm, kontrplak 5.82 mm: çubuk A'dan en az 0,1 mm ince olmalı (değilse 5 mm çubuk al ya da B'ye sığ kanal kazınır)
- ✅ çubuklar biten sap profilinin içinde, kenara en az 5.6 mm
- ✅ çubuk kanalları klavyenin altında başlıyor, gövde üstünde görünmüyor
- ✅ klavye A katmanının dışına taşmıyor (kafa boğazı dahil)
- ✅ resim alanı A: 34.6 cm², kapaklara 10.0 mm, yuvarlatma çizgisinin içinde
- ✅ resim alanı B: 39.4 cm², kapaklara 20.8 mm, yuvarlatma çizgisinin içinde
- ✅ isim alanı kafanın içinde (25 mm uzunluk)
- ✅ burgu burcu kafayı sıkıyor: kafa burgu yerinde 17.46 mm, burç dibe oturunca pul kutudan 14.40 mm uzakta (pay +3.1 mm; 0,8 ile 5 arası olmalı)
- ✅ en alt sargı (burcun üstü, kafa yüzünden 3.7 mm) sıfır perdenin tepesinden 3.4 mm aşağıda: tel sıfır perdeye oturur. Bastırma açısı E 2.4°, A 1.0°, D 1.3°, G 2.9° (tarak teli aşağı tutmaz; A ve D için tel bastırıcı, kart 31-4)
- ✅ milde sargıya 5.7 mm yer: E teli 1.8 tur (en az 1,5)
- ✅ burgu kutuları kafa arkası plakasının tam kalın yerinde: rampanın bitişine en yakın kutu 6.8 mm
- ✅ kulak vidası 6.4 mm giriyor, kafanın önünde 11.1 mm tahta kalır
- ✅ A teli E burgusunun sargısını 3.5 mm ile geçiyor
- ✅ D teli G burgusunun sargısını 3.5 mm ile geçiyor
- ✅ klavyede en ince tahta 2.4 mm (nokta ile perde yuvası); nokta ile perde yuvası 2.4, sıfır perde ile tarak yuvası 3.1, tarak yuvasının yanları 3.3, yuva uçlarındaki kenar şeridi 2.9
- ✅ köprüde telin arkaya kırılma açısı ~16° (piezo için ≥15°)
- ✅ en kısa eşik yuvadan 3.7 mm çıkıyor
