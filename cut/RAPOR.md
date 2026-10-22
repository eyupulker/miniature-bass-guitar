# Kesim dosyaları · rapor

Üretildi: `tools/cutfiles.py` · el: **solak** · isim: **(yok, şablon üretilmedi)**

## ⚠️ Tahmini değerler

Bu bölümler henüz ölçülmedi (`olcumler.toml` içinde `olculdu = false`). Dosyalar bu tahminlerle üretildi; **ölçmeden son kesimi yapma.** Deneme dosyaları (`00-…`) tahminle de kesilebilir.

- `kontrplak`, `pleksi`, `lazer_kontrplak`, `lazer_pleksi`, `teller`, `perde_teli`, `cubuk`, `kavela`, `burgu`

## Lazer ayarı

| Renk | Ne | Sıra |
|---|---|---|
| 🔵 mavi `#0000FF` | kazıma çizgisi (yazı, durma çizgisi, tarama): **düşük güç, kesmeden** | 1 |
| 🟣 mor `#FF00FF` | iç kesimler (delik, yuva, kanal) | 2 |
| 🔴 kırmızı `#FF0000` | dış kesim (parçanın kenarı) | 3, en son |

Her dosyanın SVG ve DXF hali var, ikisi de aynı. RDWorks DXF'i, LightBurn ikisini de rahat açar. Ölçek **mm, 1:1**. İçeri alınca bir parçanın ölçüsünü kumpasla kontrol et (örneğin deneme kartı 175 × 98 mm).

Kullanılan kerf: kontrplak **0.20 mm**, pleksi **0.15 mm**. Parçalar bu kadar büyük çizildi, delikler bu kadar küçük.

## Dosyalar ve kesim sırası

### `10-kontrplak-1` · Kontrplak levha 1 (80 × 75 cm, damar yatay)

![10-kontrplak-1](10-kontrplak-1.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| A | 1 | ön katman: gövde + sap + kafa, tek parça | kazıma yüzü yukarı = ön/üst |
| B | 1 | ikinci katman: sap arkası, yüzü ARKAYA bakar | kazıma yüzü yukarı = gitarın ARKASI |
| 3 | 1 | gövde katmanı 3, yazılı yüz öne (sapa) bakar | kazıma yüzü yukarı = ön/üst |
| klavye | 1 | klavye: 21 perde yuvası, tarak yuvası, 9 nokta | kazıma yüzü yukarı = ön/üst |
| takoz1 | 1 | perdeli klavyeyi yapıştırma takozu (perde yuvalı) | kazıma yüzü yukarı = ön/üst |
| takoz2 | 1 | perdeli klavyeyi yapıştırma takozu (düz) | kazıma yüzü yukarı = ön/üst |

### `11-kontrplak-2` · Kontrplak levha 2 (80 × 75 cm, damar yatay)

![11-kontrplak-2](11-kontrplak-2.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| 1 | 1 | arka katman, kazıma yüzü ARKAYA bakar | kazıma yüzü yukarı = gitarın ARKASI |
| 2 | 1 | gövde katmanı 2, yazılı yüz öne (sapa) bakar | kazıma yüzü yukarı = ön/üst |
| köprü-şablonu | 1 | köprüyü ortalar; çentik klavyenin ucuna oturur | kazıma yüzü yukarı = ön/üst |
| jak-kılavuzu-1 | 1 | SONRA: 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön/üst |
| jak-kılavuzu-2 | 1 | SONRA: 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön/üst |
| jak-kılavuzu-4 | 1 | SONRA: 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön/üst |
| düğme-deliği-kılavuzu | 1 | SONRA: elektronikle. Pencere köprü tarafı manyetik kapağına oturur | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-1 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-1 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-2 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-2 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |
| jak-kılavuzu-3a | 1 | SONRA: 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön/üst |
| jak-kılavuzu-3b | 1 | SONRA: 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür | kazıma yüzü yukarı = ön/üst |
| kavela-şablonu-alt | 1 | kavela kesme şablonu, dolu taban | kazıma yüzü yukarı = ön/üst |
| kavela-şablonu-orta | 1 | 4 delik | kazıma yüzü yukarı = ön/üst |
| kavela-şablonu-üst | 1 | soldaki 2 delik: 2 kat derin | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-3 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-3 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-4 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |
| zımpara-takozu-4 | 2 | ikişer kat yapıştır | kazıma yüzü yukarı = ön/üst |

### `00-deneme-kontrplak` · DENEME: kontrplak levha 2'nin sağ üst köşesi (önce bu)

![00-deneme-kontrplak](00-deneme-kontrplak.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| deneme-kartı | 1 | kerf (düşen 20 mm kare), perde yuvası, kavela, çubuk ve kazıma denemesi | kazıma yüzü yukarı = ön/üst |
| mini-gövde-1 | 1 | boya ve yuvarlatma denemesi, 5 kat | kazıma yüzü yukarı = gitarın ARKASI |
| mini-gövde-2 | 1 | boya ve yuvarlatma denemesi, 5 kat | kazıma yüzü yukarı = ön/üst |
| mini-gövde-3 | 1 | boya ve yuvarlatma denemesi, 5 kat | kazıma yüzü yukarı = ön/üst |
| mini-gövde-4 | 1 | boya ve yuvarlatma denemesi, 5 kat | kazıma yüzü yukarı = ön/üst |
| mini-gövde-5 | 1 | boya ve yuvarlatma denemesi, 5 kat | kazıma yüzü yukarı = ön/üst |
| deneme-sap-klavye | 1 | 10 cm sap örneği, klavye | kazıma yüzü yukarı = ön/üst |
| deneme-sap-A | 1 | 10 cm sap örneği, A katmanı | kazıma yüzü yukarı = ön/üst |
| deneme-sap-B | 1 | 10 cm sap örneği, B katmanı (yüzü arkaya) | kazıma yüzü yukarı = gitarın ARKASI |

### `20-pleksi` · Pleksi 3 mm siyah döküm (50 × 35 cm)

![20-pleksi](20-pleksi.png)

| Parça | Adet | Ne için | Yüz |
|---|---|---|---|
| arka-kapak | 1 | elektronik boşluğunun arka kapağı; yazılı yüz içe | — |
| R6 | 1 | 6 mm yuvarlatma mastarı | — |
| R3 | 1 | 3 mm yuvarlatma mastarı | — |
| köprü-taban | 1 | köprü alt plakası; telin kablosu için yarık | yazı alt yüzde kalır |
| köprü-K-4 | 1 | düğüm katı, eğim -4 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-T-4 | 1 | üst kat, eğim -4 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-K-2 | 1 | düğüm katı, eğim -2 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-T-2 | 1 | üst kat, eğim -2 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-K0 | 1 | düğüm katı, eğim +0 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-T0 | 1 | üst kat, eğim +0 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-K+2 | 1 | düğüm katı, eğim +2 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-T+2 | 1 | üst kat, eğim +2 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-K+4 | 1 | düğüm katı, eğim +4 mm (E ucu geride) | yazı alt yüzde kalır |
| köprü-T+4 | 1 | üst kat, eğim +4 mm (E ucu geride) | yazı alt yüzde kalır |
| N3 | 1 | sap mastarı, 3. perdede | — |
| N7 | 1 | sap mastarı, 7. perdede | — |
| N12 | 1 | sap mastarı, 12. perdede | — |
| manyetik-kapağı-1 | 1 | süs kapağı, kazınmış manyetik başları | — |
| manyetik-kapağı-2 | 1 | süs kapağı, kazınmış manyetik başları | — |
| perde-terazisi-55 | 1 | üç perdeye birden değen düz kenar | — |
| perde-terazisi-30 | 1 | üç perdeye birden değen düz kenar | — |
| eşik+1.0 | 1 | alt eşik, 12. perdede ~3.50 mm aksiyon | — |
| eşik+0.5 | 1 | alt eşik, 12. perdede ~3.25 mm aksiyon | — |
| eşik+0.0 | 1 | alt eşik, 12. perdede ~3.00 mm aksiyon | — |
| eşik-0.5 | 1 | alt eşik, 12. perdede ~2.75 mm aksiyon | — |
| eşik-1.0 | 1 | alt eşik, 12. perdede ~2.50 mm aksiyon | — |
| tarak | 1 | sıfır perdenin arkasındaki tarak | — |
| tarak-yedek | 1 | yedek tarak, ters sıralı (asıl tarak ters çevrilince de aynı işi görür) | — |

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
| maske-A | 1 | resim alanı A maskesi; kazınmış çizgiye oturt | — |
| maske-B | 1 | resim alanı B maskesi; kazınmış çizgiye oturt | — |
| maske-deneme | 1 | mini gövdedeki elips | — |
| harf-deneme | 1 | harf şablonu denemesi | — |

## Sayılar

- Kontrplak 6.00 mm → gövde 30.0 mm, sap derinliği 18.0 mm (klavye dahil, perdesiz), kafa 12.0 mm.
- Sap çubukları: **2 × 358 mm** kes (kanal 359 mm), çap 6.0 mm, merkezleri sap ekseninden ±11 mm.
- Kavela: gövde pimi 3 × 29 mm; klavye noktası 7 × 12 mm (A'ya da girer) + 2 × 6 mm (12. perde, sadece klavye). Kavela şablonu bu boyları verir.
- Eşik yüksekliği (aksiyon 3.00 mm için): 10.90 mm. Set: ±0,5 ve ±1,0 mm, yani 12. perdede ±0,25 ve ±0,5 mm.
- Tel altı yüksekliği eşikte 43.3 mm (gövde üstünden 13.3 mm).
- Köprü plakaları vidalarla tutulur, yapıştırılmaz. Eğim seti −4…+4 mm (E ucu G ucuna göre geride).
- Klavye 362 mm, sıfır perde ile tarak yuvası arası 2.5 mm.

### Perde boyları (yuva boyu = perde teli boyu)

| Perde | Sıfırdan uzaklık (mm) | Tel boyu (mm) |
|---|---|---|
| 0 | 0.00 | 40.0 |
| 1 | 28.51 | 41.0 |
| 2 | 55.42 | 41.8 |
| 3 | 80.82 | 42.7 |
| 4 | 104.80 | 43.5 |
| 5 | 127.43 | 44.3 |
| 6 | 148.79 | 45.0 |
| 7 | 168.95 | 45.6 |
| 8 | 187.98 | 46.3 |
| 9 | 205.94 | 46.9 |
| 10 | 222.89 | 47.4 |
| 11 | 238.90 | 48.0 |
| 12 | 254.00 | 48.5 |
| 13 | 268.26 | 48.9 |
| 14 | 281.71 | 49.4 |
| 15 | 294.41 | 49.8 |
| 16 | 306.40 | 50.2 |
| 17 | 317.72 | 50.6 |
| 18 | 328.39 | 51.0 |
| 19 | 338.48 | 51.3 |
| 20 | 347.99 | 51.6 |

## Kontroller

- ✅ A ve B katmanlarının çizimi geçerli
- ✅ elektronik boşluğu ile gövde kenarı arası en az 12.1 mm
- ✅ pim 1 (35, -26) boşluklara değmiyor
- ✅ pim 2 (85, -28) boşluklara değmiyor
- ✅ pim 3 (140, 26) boşluklara değmiyor
- ✅ pim 1 köprünün her konumunda köprünün altında kalıyor
- ✅ kablo yarığı köprü −10,7…+1,3 mm kaydığında da örtülü
- ✅ köprü vidaları B'de dolu tahtaya giriyor
- ✅ arka kapak vidaları 2. katta dolu tahtaya giriyor
- ✅ arka kapak yuvarlatma bölgesinin içinde, düz yüzde oturuyor
- ✅ 9V pil arka açıklıktan giriyor ve B cebine oturuyor
- ✅ pil derinliği 24.0 mm (pil 17,5 mm)
- ✅ düğme altında B cebi var: üst kalınlık sadece A, 6.0 mm
- ✅ çubuk (6.0 mm) A katmanından (6.0 mm) kalın değil
- ✅ çubuklar biten sap profilinin içinde, kenara en az 5.1 mm
- ✅ resim alanı A: 34.6 cm², kapaklara 10.0 mm, yuvarlatma çizgisinin içinde
- ✅ resim alanı B: 39.4 cm², kapaklara 20.8 mm, yuvarlatma çizgisinin içinde
- ✅ A teli E burgusunun sargısını 2.9 mm ile geçiyor
- ✅ D teli G burgusunun sargısını 3.1 mm ile geçiyor
- ✅ köprüde telin arkaya kırılma açısı ~17° (piezo için ≥15°)
- ✅ tarak yuvalarının tabanı sıfır perdenin tepesinden 0,8 mm aşağıda (tel sıfır perdeye bastırır)
- ✅ en kısa eşik yuvadan 3.9 mm çıkıyor
