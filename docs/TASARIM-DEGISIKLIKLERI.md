# Tasarım değişiklikleri

Bu dosya mini basın tasarım kararlarını ve değişikliklerini tarih sırasıyla, nedenleriyle ve commit kodlarıyla listeler.
Son güncelleme: 18 Kasım 2026

**Okuma notu**

- Tarihler 2026. 25 Ekim – 16 Kasım arası değişiklikler 18 Kasım'da commit edildi: ölçüler, köprü ve kesim dosyaları `2e5b240`, kılavuz kartları `b734473`, 17 Kasım yöntemleri ve vidalar `d625fe8`. "—" = dosyaya yansıyan bir değişiklik değil (karar, alışveriş ya da el işi yöntemi).
- **Açık** = karar ya da iş bekliyor.
- Kesim dosyaları `tools/cutfiles.py` (kod `tools/bass/` içinde) ile `olcumler.toml`'dan üretilir. Ölçü değişince dosyalar yeniden üretilir.

## Genel konsept

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 15 Eki | Hazır sap + lazerle kesilmiş gövde → **tamamen lazerle**, sap gövdeden geçen (neck-through) katmanlı 6 mm huş kontrplak | Kullanıcı sıfırdan yapımı seçti; sap ile gövde arasında ek yeri yok | — (repo yoktu) |
| 15 Eki | Görünüş: Ibanez SR300EB çizgisi, gövde × 0,70, kafa × 0,85 | Referans model; kafa küçülünce burgular sığmıyor | — |
| 22 Eki | Sağ elle → **solak, çevrilebilir**: simetrik tarak, ayna eğim plakaları, yedek askı pimi | Hediye edilecek kişi solak; sağ elle çalma ihtimali var; el testi sürprizi bozar | `da439e1` |
| 22 Eki | Tüm ön yüz boyalı → iki **boyasız resim alanı** (A 34,6 cm², B 39,4 cm²) | Kendi resmini çizebilsin | `da439e1`, `e31caf4` |
| 22 Eki | Elektronik hemen → **1 Kasım'dan sonra**; gövde elektroniğe hazır kesilir (boşluk, cepler, kablo yarığı) | Zaman | `da439e1` |
| 23–24 Eki | Ibanez'deki gibi gövde eğimleri → **yok** | Çevrilebilirlik, zaman, el işi riski | — |
| 24 Eki | 1 Kasım kesin tarih → **esnek hedef**; kesin şart "çalınabilir" | Takvim; hediye edilecek kişiye gecikebileceği söylendi | `67695e5` |

## Ölçek, sap, katmanlar

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 15 Eki | "~21 inç uke-bas" → **20 inç (508 mm)** ölçek | Kauçuk teller 20–21 inç sapa uygun; gövde ölçüsü | — |
| 15 Eki | 16 perde → **20 perde + sıfır perde** | Aynı gece değişti (kaynaklar çelişiyor, son hali bu) | — |
| 15 Eki | Karbon çubuk → 10 × 10 alüminyum boru → 6 × 6 çubuk → **Ø6 alüminyum çubuk** | Boru 6 mm katmana sığmıyor; 6 × 6 çubuk bulunamadı | — |
| 22 Eki | Kural: kontrplak ≥ 6,1 mm ise 6 mm çubuk, değilse 5 mm; yedek M6 saplama | Kontrplak kalınlığı bilinmiyordu | `25f6e97` |
| 23 Eki | Ø6 alüminyum → **M5 gijon**, 2 × 345 mm, A'daki kanallara epoksi | Dolu alüminyum yok; çubuklar kesitin ortasına yakın, sertliğe katkıları küçük (%3–7); hafif ve ucuz | `b5e6568`, `67695e5` |
| 23 Eki | Levha 80 × 75 ya da 100 × 70 → **76 × 76 cm** | Alınan plaka boyu | `d5eea0f` |
| 24 Eki | Kontrplak 6,0 (tahmin) → **5,82 mm** | 16 plaka 3 yerden ölçüldü; ortalama 5,83 (düzensizler hariç) | `4b88c5c`, `a994471` |
| 24 Eki | Çubuk kanalı çizimi 5,90 → 4,90 | M5'e göre (6 mm'den kalmıştı) | `4b88c5c` |
| 25 Eki | Çubuk kanalı 4,90 → **5,00** | Çubuk atölyede yoktu; bol taraf seçildi, boşluğu epoksi doldurur | `2e5b240` |
| 25 Eki | 20 inç → 21 inç ve/veya gövde 0,80 önizlemesi → **benimsenmedi**, 20 inç kaldı | "Boyut" isteği üzerine aynı ölçekte çizildi; levhalar aynı gün 20 inçle kesildi | `c80279a` |
| 26 Eki | Gövde pimi 29 → **28 mm** | 5 × kontrplak − 1; A'nın önünde 1,1 mm çukur, köprü ve kapaklar örter | `2e5b240` (rapor); kart 25-3 18 Kasım'da düzeltildi |

## Ses ve elektronik

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 15 Eki | Telefon mikrofonu → gerçek manyetik isteği → **eşik altı piezo** | Kauçuk (poliüretan) tel manyetik değil | — |
| 15 Eki | Telefon uygulamasıyla akort ve düğme → **park edildi**; tek gerçek ses düğmesi, dekoratif pleksi "manyetik kapakları" | Basitlik; telefon ses yolunda değil | — |
| 15 Eki | Piezo + Artec EPP-PLUS-A preamfi + Midex RPA-20 amfi | Piezo preamfisiz basları kaybeder | — |
| 22 Eki | Küçük pil kapağı → **arkada vidalı siyah pleksi kapak** ve altında boşluk; B'de pil ve ses düğmesi cepleri | Jakın iç somunu, pil ve pot sonra takılabilsin; düğme altında üst kalınlık tek kat | `da439e1` |
| 22 Eki | Çıkarılabilir kuyruk tapası → **jak deliği sonra**, lazerle kesilmiş 4 katlı kılavuzla | Tapa boyada dikiş izi bırakırdı | `da439e1`, `3c8457c` |
| 22 Eki | Eşik yuvasında piezo dolgu şeridi → **yok**; eşikler piezosuz boyda | Piezo ölçüsü bilinmiyordu; piezo gelince yeni eşikler kesilir | `da439e1` |
| 24 Eki | Hazır Artec EPP-PLUS-A → **kendi preamfi** (TL072, 10 MΩ giriş) + Artec PP607/PP617 piezo şeridi | ~1.200–1.500 TL'ye karşı ~3.610 TL; şerit yurt içinde var | `67695e5` (sayfada seçenek) |
| 24 Eki | ESP32 ile ses işleme → **gövdeye girmez** | Zayıf ADC, yüksek akım, gürültü | — |
| 24 Eki | Amfi → harici ses kutusu ve kulaklık/bilgisayar (plan) | Ev kullanımı | — (**açık**) |
| 24 Eki | Arka açıklık düğme cebini örter; kapak vidaları jak somunundan ≥ 15 mm uzak | İnceleme bulgusu | `3c8457c` |
| 26 Eki | Piezo şeridi ölçüldü: 58 × 2,54 × 2,21 mm. `piezo = 0` kalır, elektronikle 2,21. Eşik kontrolü piezoyu hesaba katar | Şerit yuvaya sığıyor; eşikler sonra 2,21 mm kısalır | `2e5b240` |
| — | Preamfi, jak, ses düğmesi, piezo takılması (kart S-1, S-2, S-3) | Sonraya bırakıldı | **açık** |

## Kafa ve burgular

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 22 Eki | "Mil enine delikli olmalı" → **tepeden yarıklı (Fender tipi) mil de olur** | Kala'nın kendi U-Bass burgusu da tepeden delikli | `1e21cee` |
| 22–24 Eki | Burgu: **DerJung DJ242B** siyah, tekli, 2 sol + 2 sağ | 2+2 setler tükenmiş | `b53fe28` |
| 24 Eki | Üretici çiziminden tahmin: Ø14 delik, 55 g, iki katlı kafa + ince pul | Burgular henüz gelmemişti | `96fcc2c` |
| 24 Eki | Sol/sağ etiketi yok → kulağı aşağıda olanlar E ve A, yukarıda olanlar D ve G | Solak kafada anahtar dışa, mil sıfır perdeye baksın | `db98019` |
| 25 Eki | İki katlı kafa (11,64 mm) → **kafa arkasına üçüncü kat** (burgu yerinde 17,46 mm) | Burç 14,40 mm'de dibe oturuyor, iki kat sıkılmıyor. Öne halka sargıyı yükseltir, tel sıfır perdeden kalkar | `14116dd` |
| 25 Eki | Kafa arkası plakası gövdeyle → **perde düzlemeden sonra** (kart 27-K) | Plaka kafadan 5,8 mm sarkıyor; klavye yapıştırma ve perde düzlemede sap tahtaya boydan boya yaslanmalı | `eab4dee` |
| 25 Eki | Burgu deliği çizimi **13,7** (bitmiş ~13,83) | Burgu atölyede yoktu, hesapla | `2e5b240` |
| 27 Eki | Teli mil yarığından geçirme → **kilit sargı** | Teller 3,16–5,03 mm, yarık 2,35 | `b734473` (kart 31-4) |
| 30 Eki | Ahşap gövdeli, sonsuz vidalı kendi burgumuz → **reddedildi** | Lazerle kesilmiş dişli uzun sürede dayanmaz; kafa deliğine uyum; süre | — |
| açık | E telinde milde ~1,1 tur yer (en az 1,5 isteniyor). Kilit sargı denemesi; olmazsa kafa arkası plakası ~4 mm'ye inceltilir | Kalın E teli | **açık** |

## Klavye ve perdeler

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 22 Eki | Önce klavye, sonra perde → **önce perdeler gevşek klavyeye**, sonra klavye yapıştırma | Düz masada daha kolay; yuvaya tutkal kaçmaz | `da439e1` |
| 22 Eki | Çivi → **nokta kavelaları hizalama pimi** (6 mm; 3, 5, 7, 9, 15, 17; 12'de çift). 19. perde noktası yok | Klavye yapıştırırken kaymaz; 19'da perde yuvasına 1,7 mm kalıyordu | `0a8e4cf` |
| 22 Eki | Perde yuvası kenara 1,9 mm kala → **3 mm kala** biter; diş kesme yok | Kenar şeridi sağlam; uçlar ele batmaz | `e31caf4` |
| 22 Eki | Tarak kafada → **klavyedeki yuvada** (sıfır perdenin 3,5 mm arkası) | Kafaya yuva açmak boğazı 6 mm'ye indirirdi | `da439e1`, `0a8e4cf` |
| 24 Eki | Perdeler olduğu gibi → **düzletilip basılır**, klavye yapıştırılınca hepsi düzlenip parlatılır (kart 27-P); pres takozu ve 21 perde arası maske | Perdeler 9,5 inç kavisli geliyor; yuvalar boydan boya kesik, yükseklik oturmaya bağlı | `b40b2c8` |
| 25 Eki | Takoz 1 perde pencereleri **taç + 0,35 mm** her yana (3,37 mm) | Taç 2,67 mm ölçüldü | `5b890d9`, `ea152b8` |
| 25 Eki | Tarak yuvası için **kontrplak yuva dolgusu** | Basarken ve yapıştırırken yüzey düz kalsın, yuvaya tutkal dolmasın | `eab4dee` |
| 25 Eki | Perde yuvası çizimi 0,30 → **0,40** | Diş 0,51 + kerf 0,13 hesabı | `2e5b240` |
| 3 Kas | İşkenceyle düzletme → **elle bükme**, 0,4 mm kâğıt testi; perde ortalanarak kesilir; japon takoz kalkınca | Metal yaylanıyor; takoz sıkılıyken japon sürülemiyor | `b734473` (kart 25-4) |
| 3 Kas | Klavye boyası (venge su bazlı boya) → **Bianca su bazlı renkli vernik, Venge**, 3 kat; üstüne mat vernik yok | Bauhaus'ta bulunan; parlak kat yeterli | — |
| 17 Kas | Taşan perde ucunu söküp kısaltma → **yerinde eğeleme**, kenardan 3,00 mm'de bant çizgisi | Sökmek riskli; beklenen asimetri ≤ 0,3 mm | `d625fe8` (kart 26-U) |
| 17 Kas | Japon boydan boya → **sadece uçlara**, eğelemeden sonra, iğne ucuyla | Üstten ve arkadan çekilmedi; perdeyi tırtıllar tutuyor | `d625fe8` (kart 26-U) |
| 17 Kas | Klavye kenarlarını perde uçlarına kadar zımparalama → **reddedildi** | 3 mm kenar şeritleri yuvalı klavyeyi bir arada tutuyor | — |

## Köprü, eşik, tarak

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 15 Eki | Sıfır perde + pleksi tarak; vidalı pleksi köprü; değiştirilebilir sert pleksi eşikler | Sert eşik piezoya net ses verir; aksiyon eşikle ayarlanır | — |
| 22 Eki | Tek düz eşik + simetrik köprü → **3 katlı köprü** (taban, K, T), sadece vidayla; 5 eğim çifti (−4 … +4) ve 5 eşik | Kauçuk telde her telin oktavı farklı olabilir; ters çevirince aynası kullanılır | `da439e1` |
| 22 Eki | Ters sıralı yedek tarak → **tek simetrik tarak** + bir yedek | Tarak simetrik; döndürülüp takılır | `0a8e4cf` |
| 22 Eki | Köprü ayar aralığı kuyruğa 10 mm, sapa 1,3 mm | Oktav payı; −8'den sonra köşeler yuvarlatmaya biner | `e31caf4` |
| 24 Eki | Köprüde tel aralığı 16 → **15 mm**; düğüm cebi taban ve K'da; tarak daha yüksek | İnceleme bulgusu | `3c8457c` |
| 25 Eki | **Tel bastırıcı** listeye (A ve D için, sıfır perdenin ~20 mm arkası) | Sıfır perdede A 1,0°, D 1,3°; tarak teli aşağı tutmuyor | `eab4dee` (alınmadı, **açık**) |
| 27 Eki | Düğüm cebi → **pul yok, Ø8 × 15,5 mm tutucu köprünün arka yüzüne yaslanır**; tel T'nin 4 mm'lik tavanı altından geçer; plakalar 5 mm öne | Teller ölçüldü; uç tutucu cebe sığmaz. Köprü kuyruğa 6 mm'den fazla kayarsa tutucular kenardan taşar | `2e5b240`; onay 16 Kas |
| 16 Kas | Pleksi kalınlığı 3,0 → **2,95**; kerf **0,245**; eşik yuvası çizimi 2,90 → **2,65** | Pleksi deneme kartı ölçüldü | `2e5b240` |
| 16 Kas | Taraktaki tel ortaları ±15 / ±5 → **eşit aralık** (−14,25 / −4,15 / 5,44 / 14,25; aralık 5,22 mm) | E teli perde ucuna yakındı (1,0–1,7 mm → 1,7–1,9 mm). 10 → 9,5 mm daraltma önerisi yerine | `2e5b240` |
| 16 Kas | Deneme kartı etiketleri bir → **iki ondalık** | 2,55 "2,6" görünüyordu | `2e5b240` |
| — | Pleksi vida deliği (~3,85) ve tarak tel payı (0,20) | Vida ve tel yanında değildi, denenmedi | **açık** |

## Malzeme

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 22 Eki | Kontrplak: **6 mm huş, iç mekân tutkallı** tercih; marin de olur ama daha zor kesilir, kenarı koyulaşır; kavak yalnız gövde katlarına | Lazerde temiz kesim | — |
| 23 Eki | Mastarlar (N3/N7/N12, R6/R3, perde terazileri) pleksiden → **kontrplak levha 2** | Pleksi yoktu; pleksi yalnız montaj parçalarına | `29a2d1a` |
| 23 Eki | Ses düğmesi başlığı satın alma (268 TL) → **lazerle huştan** (3 disk, 2 takım) | Ucuz ve kolay | `db2cc36` |
| 23 Eki → 16 Kas | 3 mm siyah döküm akrilik → **2,8 mm siyah döküm pleksi** (Pleksi Online); ölçülen 2,95 | Bulunabilen ürün | `29a2d1a`; ölçü `2e5b240` |
| 25 Eki | Kavela deliği çizimi 5,80 → **5,90** | Kavelalar düzensiz; kalın gelen zımparalanır | `2e5b240` |

## Kapaklar ve vidalar

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 22–26 Eki | Köprü 3,5 × 16; arka kapak 3 × 12; manyetik kapaklar **2,5 × 8** (yuvarlak başlı, havşa değil) | 10 mm vida manyetik kapak 1'in altındaki pil cebine taşar | `25f6e97`, `0a8e4cf` |
| 17 Kas | Köprü: **Suki 3,5 × 16 PZ2** (alındı, 4 adet) | Önerilen kutu havşa başlıydı | — |
| 17 Kas | Arka kapak 3 × 12 → **DIN 7981 2,9 × 13** yuvarlak başlı sac vidası (plan) | SPAX 3 × 10 yok; 3,5 mm vida 3,65 mm'lik pleksi deliğini çatlatır | `d625fe8` (alım **açık**) |
| 17 Kas | Manyetik kapak 2,5 × 8 → **DIN 7981 2,9 × 6,5**, delik elle 3,5 mm'ye (ya da 2,2 × 6,5) (plan) | 2,5 × 8 bulunamadı; vida en fazla ~8,5 mm olabilir | `d625fe8` (alım **açık**) |

## Boya ve yüzey

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 15 Eki | Şeker elma: astar, gümüş, transparan kırmızı × 2, akrilik vernik; kafadaki isim şablonla çıplak ahşap; sap yağlı | Referans rengi | — |
| 22 Eki | **Dolgu astarı**; resim alanları boyadan önce mat vernikle mühürlenir | Kat çizgileri parlakta görünür; bant çıplak ahşapta sızdırır | `0a8e4cf` |
| 22 Eki | **Yedek boya planı** (kart 28-Y): şeffaf kırmızı su bazlı boya + vernik, bir gün | Takvim sıkışırsa | `0a8e4cf` |
| 26 Eki | Mühür verniği "parlak da olur" → **mat ve mumsuz** | Kalem ve bant tutsun | — |
| 27 Eki | Şeker elma sprey → belki **hediye edilecek kişi kendisi boyar** (mühür + akrilik boya/kalem + vernik); sprey siparişi bekletiliyor | Kişisel; sprey ve maske masrafı kalkar | — (**açık**) |
| — | Kafadaki isim | Seçilmedi; hizalama artıları kazınıyor | **açık** |

## Kesim dosyaları ve üreteç

| Tarih | Önce → sonra | Neden | Commit |
|---|---|---|---|
| 22 Eki | Elle çizim → **Python üreteci**: `olcumler.toml` → SVG + DXF + önizleme + `cut/RAPOR.md` + kontroller | Ölçü gelince dosyalar yeniden üretilsin | `da439e1` |
| 22 Eki | Her dosyada köşe artıları | Deneme ve levha aynı köşeden başlasın | `e31caf4` |
| 25 Eki | R12 DXF yedeği; mavi katman çizgi modu uyarısı; deneme kartı ayrı plakada; girdi kontrolü (saçma ölçüde durur) | Kesim günü riskleri | `eab4dee` |
| 25 Eki | Köşe artıları → **kaldırıldı**, iş çerçevesi parçalar kadar; "Order of layer" ve File → Import notları | Annemin uyarısı; DENEME2'de parçalar erken düştü | `2e5b240` |
| 25 Eki | Lazer ölçüleri: kerf 0,13, perde yuvası ,40, burgu 13,7, çubuk 5,0, kavela 5,9 | Kontrplak deneme kartı | `2e5b240` |

## Benimsenmeyen ya da bekleyen fikirler

- **21 inç sap, gövde 0,80** (25 Ekim, `c80279a`): önizleme yapıldı, uygulanmadı. Büyük gövde fazladan plaka ve ~270 g getiriyordu.
- **Kafayı küçültmek** (kafa × 0,80): burgu kutuları çarpışır, yapılmadı.
- **Telefon uygulaması** (15 Ekim): park edildi.
- **Fender tını eşleme (EQ)** (24 Ekim): önce yazılımda denenmesi önerildi, yapılmadı.
- **Kafa önüne halka** (25 Ekim): sargıyı yükseltir, tel sıfır perdeden kalkar. Reddedildi.
- **İkinci incelemenin önerileri** (25 Ekim): kafa arkasını 1,5–2 mm zımparalamak ve E yarığını 2,8–3,0 mm'ye açmak reddedildi.
- **Kendi burgumuz** (30 Ekim): reddedildi.
- **Tarağı 10 → 9,5 mm daraltmak** (16 Kasım): yerine eşit aralık seçildi.
- **Klavye kenarını zımparalamak** (17 Kasım): reddedildi.
- **Döner taşlı alet (Dremel) ile genel şekillendirme** (27 Ekim): önerilmedi; dalga ve yanık bırakır, durma çizgisini geçer. Yalnız burgu deliği, tutkal artığı ve sonraki jak/düğme delikleri için olur.
