# Proje günlüğü

Bu dosya solak mini basın yapımını 15 Ekim – 18 Kasım 2026 arasında gün gün kaydeder: ne kararlaştırıldı, ne alındı, kesildi, yapıştırıldı, ölçüldü.
Son güncelleme: 18 Kasım 2026

**Okuma notu**

- Bütün tarihler 2026. Commit kodları `git log` ile bulunur.
- 25 Ekim'den (`eab4dee`) 16 Kasım'a kadarki işler 18 Kasım'da commit edildi: ölçüler ve köprü `2e5b240`, kılavuz `b734473`.
- **Açık** = bitmedi ya da karar bekliyor.
- Kart numaraları `docs/yapim-kilavuzu.md` içindeki adım kartları.
- Katmanlar: A = ön katman (gövde + sap + kafa), B = ikinci katman, 1–3 = gövde katmanları. Levha 1 ve levha 2 = kontrplak kesim dosyaları.

---

## 15 Ekim, Perşembe · fikir ve ilk tasarım

- Hedef: hediye edilecek kişi için **çalınabilir** bir mini bas. İlk hedef tarih 1 Kasım.
- Makine: annemin BY Lazer FBY100B CO2 lazeri. Ruida kontrol kartı. Freze değil, metal kesmez. Gücü bilinmiyor (~100 W sanılıyor).
- Görünüş referansı: Ibanez SR300EB, Candy Apple Red.
- İlk fikir hazır sap + lazerle kesilmiş gövdeydi. Aynı gece **tamamen sıfırdan yapım** seçildi: sap gövdeden geçen (neck-through), katmanlı 6 mm huş kontrplak.
- Ölçek: "~21 inç uke-bas" isteğinden 20 inç (508 mm) çıktı. Perde: 20 + sıfır perde.
- Ses: telefon mikrofonu fikri bırakıldı. Kauçuk tel manyetiği çalıştırmaz, bu yüzden **eşik altı piezo** + preamfi + küçük bas amfisi.
- Teller: Kala Road Toad Pahoehoe (poliüretan). Çapları gelince ölçülecek.
- Sap takviyesi: Ø6 alüminyum çubuk. Karbon çubuk ve 10 × 10 boru fikirleri elendi.
- El işi için yöntem: lazerle kazınmış "boyama kitabı" çizgileri, numaralı bölgeler, mastarlar, deneme sapı.
- Bütün parçalar fiyatlandı (hepsi alınırsa ~23.290 TL). Hiçbir şey sipariş edilmedi.
- Telefon uygulaması (akort, şarkı dersi) önerildi, **park edildi**.
- İngilizce proje sayfası, 3B model ve Blender görselleri yapıldı (sağ elle, bugün hâlâ öyle).
- Sayfa yanlışlıkla internette yayınlandı; kaldırılması istendi. O günden beri kural: hiçbir şey yayınlanmaz, dosyalar yerelde kalır.

## 16–21 Ekim · kayıt yok

## 22 Ekim, Perşembe · gece işi, ilk alışveriş

- Gece: Türkçe sayfa yapıldı. Kontrplak tanımı: 6 mm huş, iç mekân tutkallı. Annemde huş yok, alınacak.
- Kararlar: **solak ama çevrilebilir** (simetrik tarak, ayna eğim plakaları; el testi yok, sürprizi bozar). Ön yüzde iki boyasız resim alanı (A + B). Elektronik 1 Kasım'dan sonra, gövde "elektroniğe hazır".
- 04:30 yerel git açıldı (`0dd1fd1`). Aynı gece: `25f6e97` alışveriş listesi, `da439e1` kesim üreteci (`tools/cutfiles.py`), `6ed3d38` sayfa ve 10 günlük takvim, `0a8e4cf` yapım kılavuzu ve gece notu, `40bc44e`, `ad066a1`.
- Bağımsız denetim 14 sorun buldu, hepsi düzeltildi (`e31caf4`, `b537fda`).
- 12 tasarım kararı onaya sunuldu (`docs/arsiv/GECE-NOTU-22-EKIM.md`). Kesim bunlarla yapıldı.
- Gündüz **alındı:** ahşap tutkalı, epoksi, dijital kumpas, japon yapıştırıcısı.
- Bauhaus'ta huş sadece 9 mm ve marin. Taksim'deki müzik dükkânlarında tel yok.
- İnternetteki kontrplak satıcısının yorumları incelendi: iki plakadan birinin kusurlu gelme ihtimali ~1/4. Yerel alım önerildi.
- Burgu: 2+2 setler tükenmiş. Tekli DerJung DJ242B (2 sol + 2 sağ) önerildi. Perde teli: Fender Standard Medium Jumbo.
- Burgu kuralı düzeltildi: tepeden yarıklı (Fender tipi) mil de olur (`1e21cee`).

## 23 Ekim, Cuma · kontrplak, çubuk

- **Alındı:** 16 plaka 76 × 76 cm, 6 mm huş, iç mekân tutkallı (marin değil), Elikawood (Kemerburgaz), 5.600 TL. Dükkân partinin tamamını sattı. Bas 2 plaka kullanıyor, maliyete 700 TL yazılıyor (`c91eb4f`, `ce34730`).
- Kesim levhaları 76 × 76'ya göre yeniden dizildi (`d5eea0f`). Damar yönü notu (`d9c9098`).
- Bauhaus'ta dolu alüminyum çubuk yok, sadece boru. **Alındı:** M5 gijon, 1 m (2 × 345 mm kesilecek).
- Pleksi Bauhaus'ta yok, annemde de yok. Pleksi Online (Kağıthane) seçildi, alınmadı.
- Mastarlar pleksiden kontrplak levha 2'ye taşındı (`29a2d1a`).
- Ses düğmesi başlığı satın alınmıyor, lazerle huştan kesilecek (`db2cc36`).
- Gövde eğimi (Ibanez'deki kol ve göbek eğimi) yapılmayacak: çevrilebilirlik ve zaman.
- İşkence önerisi: en az 4 F-işkence, 200 mm.
- Sayfaya durum panosu, maliyet, levha önizlemeleri ve 13 adımlı 3B yapım eklendi (`b554883`, `d56e17f`).
- 23–24 Ekim: teller DORE'den sipariş edildi (Kala, 4 telli, 2.552 TL).

## 24 Ekim, Cumartesi · ölçüm, perde planı, burgular

- **Ölçüldü:** 16 plaka, her biri 3 yerden. 12, 15 ve 16 düzensiz. Geri kalanı 5,75–5,94 mm, ortalama 5,83. Dosyalar **5,82 mm** ile çiziliyor (`4b88c5c`, `6bf8f13`, `a994471`).
- Sayfa "Odak" görünümüne geçti (`b5e6568`, `6696141`, `098f38e`, `dde8f08`).
- Hediye edilecek kişiye gecikebileceği söylendi. **1 Kasım esnek hedef** oldu; kesin şart "çalınabilir".
- Perde planı değişti: hazır kavisli perdeler düzletilip gevşek klavyeye basılır; klavye yapıştırılınca hepsi düzlenip parlatılır. Yeni kart 27-P, pres takozu, perde arası maskeler (`b40b2c8`, `67695e5`).
- Elektronik: hazır Artec EPP-PLUS-A yerine **kendi preamfi** (TL072) + Artec PP607/PP617 piezo şeridi. ESP32 gövdeye girmez. Çıkış için harici bir ses kutusu ve kulaklık düşünüldü.
- İnceleme düzeltmeleri (`3c8457c`): köprüde tel aralığı 15 mm, arka açıklık düğme cebini örter, kapak vidaları jak somunundan uzak, tarak daha yüksek, takoz 1'de ince şerit yok, jak kılavuzu.
- Akşam **alındı:** DJ242B burgu 2 sol + 2 sağ, Fender perde teli (24 parça), piezo şeridi (modeli kayıtta yok). Tünel'deki lütiye dükkânından (gitarparca). Teller kargoda (`b53fe28`).
- Burgu ölçüm sayfası yapıldı (`docs/burgu-olcum.html`). Model, burgu fotoğraflarına göre birkaç kez düzeltildi (`075b669`, `a3a0c41`, `e62218e`, `efadb8a`, `39cfd17`, `0685865`).
- **Tartıldı:** dört burgu 250 g, tanesi 62,5 g. Üretici 55 diyordu (`94e3de1`).
- Paketlerde sol/sağ yazmıyor. Kulağı aşağıda olan ikisi E ve A'ya, yukarıda olan ikisi D ve G'ye (`db98019`).
- Levha 1'in kesimi burgular ölçülene kadar bekletildi.

## 25 Ekim, Pazar · burgu ve perde ölçümü, kesim günü

- 00:00–01:30 **Ölçüldü (burgu):** boyun Ø13,78 × 12,00, kutu 16,79 × 22,25, mil Ø9,00, yarık 2,35. Burç dibe oturduğunda pul kutudan 14,40 mm uzakta (`fd23c6c`).
- Sorun: iki katlı kafa 11,64 mm, burç kafayı sıkmaz. Karar: **kafa arkasına üçüncü kat**, burgu yerinde kafa 17,46 mm (`14116dd`).
- **Ölçüldü (perde teli):** taç 2,67 mm, diş 0,51 (tırtıllarla 0,91), parça 72,2 mm, 24 adet (`ea152b8`, ölçüm sayfası `ff9e387`). Takoz 1'in perde pencereleri taç genişliğine bağlandı (`5b890d9`).
- "Normal basa çevrilebilir mi?" sorusu: hayır (kauçuk tel, plaka boyu). 21 inç ve gövde 0,80 önizlemesi çizildi (`c80279a`). **Benimsenmedi:** levhalar aynı gün 20 inçle kesildi.
- Kesimden önce son inceleme (`eab4dee`, son commit): tarak yuvası dolgusu, numaralı jak kılavuzu, kazıma işaretleri çıplak kalan yüzlerden çekildi, mavi katman için çizgi modu uyarısı, deneme kartı ayrı plakada, kafa arkası plakası perde düzlemeden sonra (kart 27-K), R12 DXF yedeği, tel bastırıcı listeye.
- 6 mm kavela alındı.
- Öğleden sonra annemin atölyesi. Program LaserWork V6 (RDWorks ya da LightBurn değil). DXF yalnız **File → Import** ile giriyor.
- Katman ayar penceresi ancak lazer USB ile bağlanıp program yeniden açılınca açıldı. Atölyenin varsayılan ayarları karışıktı. Kullanılan: mavi kazıma 100 mm/s %12–17; iç ve dış kesim 20 mm/s %30–65.
- Annem: işin çerçevesi parçalar kadar olmalı. Köşe artıları silindi.
- DENEME2 (plaka 11): bazı parçalar içleri kesilmeden düştü. Sebep: "Order of layer" işaretsiz. Düzeltildi; DENEME3'te parçalar en sonda düştü.
- **Ölçüldü:** deneme karesi 19,90 × 19,84, kerf 0,13 mm.
- Perde teli, burgu ve M5 çubuk atölyeye getirilmemişti. Perde yuvası ,40, burgu deliği 13,7, çubuk kanalı 5,0 hesapla seçildi. Kavela deliği 5,9.
- Lazer hafızası doluydu: "File download success" dedi ama dosyayı saklamadı. Annem 2 dosya sildi.
- **Kesildi:** LEVHA2 (plaka 5), sonra LEVHA1 (plaka 2), ~20:45 bitti. Yedek plaka 10. Pleksi ve maske kesilmedi.
- A ile B'nin alt kısımları tam kesilmedi, zor çıktı. Öneri: alttan maket bıçağı, zımpara yok.
- Deneme parçaları (mini gövde, deneme sapı, deneme kartı) annemde kaldı.
- Gece evde: kuru deneme (1, 2, 3, B, A). **M5 çubuklar A'ya epoksilendi** (30 dakikalık epoksi). Evde işkence yoktu.

## 26 Ekim, Pazartesi · Bauhaus, gövde yapıştırma

- **Ölçüldü (piezo şeridi):** 58 mm boy, 2,54 mm en, 2,21 mm yükseklik, kablo uçtan çıkıyor. Eşik yuvasına sığıyor. Ölçü dosyasında piezo 0 kalıyor; elektronik takılınca 2,21 yazılacak.
- Bauhaus **alındı:** 6 Wisent F-işkence, metal eğe, tokmak, 600 su zımparası, zımpara diskleri, eksantrik zımpara, küçük demir testeresi, 6 × 30 mm kavela (50 adet).
- Vida planı: köprü 3,5 × 16, arka kapak 3 × 12, manyetik kapaklar 2,5 × 8. Hepsi yuvarlak başlı, havşa değil.
- MDF tahta yoktu. Kitaplık rafları (18,42 ve 18,15 mm) düz tahta olarak kullanıldı. Sapın altına aynı kontrplaktan 3 kat artık şerit.
- Gövde pimi 28 mm (kılavuzdaki 29 eski). A'nın önünde 1,1 mm çukur kalıyor, köprü ve kapaklar örtüyor.
- **Yapıştırıldı, aşama 1:** 1 + 2 + 3, ~16:30–16:50. Tutkal fazla taştı.
- 1 ile 2 arasında uzun boynuzda aralık kaldı. 19:17 tamir: aralığa tutkal, boynuza ayrı işkence.
- **Yapıştırıldı, aşama 2:** 3 → B → A, akşam (~21:00). Önce A'nın 6 nokta deliğinin altı B'de işaretlendi, tutkalsız bırakıldı.
- 21:12: A ile B'nin burgu delikleri biraz kaymış. İşkenceler kısa süre sökülmüştü; katmanlar artık kaymıyordu. Hemen yeniden sıkıldı.

## 27 Ekim, Salı · burgu delikleri, teller, klavye verniği

- 12:25 işkenceler söküldü. Burgu deliklerinde A–B kayması ~1,4–1,6 mm (kumpas: 14,03 / 12,44).
- Eğeleme planı iki kez değişti (önce sadece A, sonra yarı yarıya). Ölçü hedefleri tutturulamadı, göz kararına geçildi: **sadece B'nin çıkıntısı** burgu boynu geçene kadar eğelendi. Akşam: "burgu delikleri okay".
- Bauhaus **alındı:** Alpha Tools raspa seti, Knipex tepe keski, Bosch su terazisi, Bianca su bazlı vernik (Venge), ince çift taraflı bant, Edding kalem, Rich su bazlı mat vernik, zımparalar, kâğıt bant, fırçalar.
- **Teller geldi. Ölçüldü:** E 5,03, A 4,73, D 4,02, G 3,16 mm. Tahmin 3,2 / 2,8 / 2,4 / 2,0 idi. Hiçbiri burgu milinin yarığına (2,35) girmiyor. Uçta sert plastik tutucu Ø8 × 15,5 mm, pul 11,02.
- Karar: burguda **kilit sargı** (kart 31-4 güncellendi).
- Köprü yeniden çizildi: pul yok, tutucu köprünün arka yüzüne yaslanır, tel T plakasının 4 mm'lik tavanının altından geçer, plakalar 5 mm öne alındı. Sadece pleksi değişiyor, ahşap değil. Onay bekliyor.
- **Klavye:** yuvalardaki lazer yanığı temizlendi, 240 zımpara, alt yüz bantlandı. 1. kat Bianca venge ~18:10.
- Boya fikri: şeker elma sprey yerine hediye edilecek kişi kendisi boyayabilir. Karar şekillendirmeden sonra. Sprey siparişi bekletiliyor (**açık**).

## 28 Ekim, Çarşamba

- İş yok. Deneme pleksi kartının dosyaları gösterildi (`cut/00-deneme-pleksi.*`). Boyut önizlemesi için karar bekleniyor; tasarım değişmedi.

## 29 Ekim, Perşembe (doğum günü)

- Klavye: hafif zımpara (320/240), 2. kat venge. Renk eşit değil. 3. kat ertesi sabah, gün ışığında önerildi.
- Pleksi alınmadı. Köprü onayı bekliyor.

## 30 Ekim, Cuma

- Klavyeye 3. kat venge (saati kayıtlı değil; 3 Kasım'da üç kat kuru).
- Ahşap gövdeli, sonsuz vidalı kendi burgumuz düşünüldü. Hesap: lazerle kesilmiş pleksi dişli uzun sürede dayanmaz. **Reddedildi**, DJ242B kalıyor.

## 31 Ekim – 2 Kasım · kayıt yok

- 1 Kasım hedefi geçti (esnek hedefti).

## 3 Kasım, Salı · perdeler kesildi

- Klavyede 3 kat venge kurudu. Üstüne mat vernik **sürülmüyor**.
- Köprü çizimi yeniden yapıldı: `docs/gorseller/kopru-yeni.png` (16 Kasım'da onaylandı).
- Perde düzletme değişti. İşkenceyle bastırmak metali düzletmiyor, yaylanıp geri dönüyor. Yeni yol: elle bükmek; 4 kat katlanmış A4 (~0,4 mm) uçların altına girmesin. "Işık geçmeyecek kadar düz" hedefi bırakıldı.
- **Kesildi:** 21 perde (0–20), 72,2 mm'lik parçalardan ortalanarak, tepe keskiyle. 3 yedek kaldı. Kesilenler sırayla takoz 1'in yuvalarında duruyor (kullanıcının yöntemi).
- Kılavuzdaki japon sırası düzeltildi: takoz sıkılıyken sürülemez, takoz kaldırılınca sürülür.
- Gece: perdeler yapıştırıcısız klavyeye bastırıldı. Bazıları tam düz oturmadı. Japon sürülmedi.

## 4–15 Kasım · kayıt yok

- İş durdu ("proje biraz uzadı"). Pleksi alınamadı.

## 16 Kasım, Pazartesi · pleksi günü

- **Alındı:** 2 levha siyah döküm pleksi, 50 × 35 cm, "2,8 mm" diye satıldı (Pleksi Online, Kağıthane, dükkândan).
- **Ölçüldü:** levha 1: 2,97 / 2,95 / 2,94 → **2,95 mm**. Levha 2 ~2,80 (yedek).
- Köprü tasarımı **onaylandı**.
- Kullanıcı fark etti: perde uçları klavye kenarına kadar gelmiyor (yuvalar kenardan 3 mm önce bitiyor). Tarağı 10 → 9,5 mm daraltma önerisi yerine **eşit aralıklı tarak** seçildi: teller arası 5,22 mm, E teli perde ucundan 1,7–1,9 mm içeride.
- Annemin atölyesi. Pleksi ayarları: kazıma 100 mm/s %12–17, kesim 20 mm/s %40–55, Path optimize kapalı, odak ~7 mm. Lazeri yalnız kullanıcı panelden başlatır.
- **Kesildi:** PLEKSI1 (deneme kartı). **Ölçüldü:** deneme eşiği 19,90 × 9,91 (çizim 20,15 × 10,15), kerf 0,245. Eşik 2,65'lik yuvaya oturdu. Vida deliği ve tel payı denenmedi (vida ve tel yanında yoktu).
- **Kesildi:** PLEKSI2. 21 parça toplandı: arka kapak 1, köprü plakası 11, manyetik kapak 2, eşik 5, tarak 2.
- Evde: koruyucu filmler montaja kadar kalıyor (arka kapağın iç yüz filmi söküldü).
- Klavyenin 3 fotoğrafından görüntü ölçümü: perdeler düz ve doğru yerde, klavye kenarları düz. Fark perde uçlarında: elle kesilen boylar eşit değil.
- Aynı akşam lazer başka bir işin deneme kesimleri için de kullanıldı (18 Kasım'da da).

## 17 Kasım, Salı · Bauhaus, japon denemesi, klavye yapıştırma

- Bauhaus **alındı:** köprü için Suki 3,5 × 16 PZ2 yuvarlak başlı vida (4). SPAX 3 × 10 yuvarlak baş yoktu.
- Plan (alındığı teyit edilmedi, **açık**): arka kapak DIN 7981 2,9 × 13 yuvarlak başlı sac vidası; manyetik kapaklar DIN 7981 2,9 × 6,5, delikler elle 3,5 mm'ye açılarak (ya da 2,2 × 6,5).
- Son tasarım değişikliklerinin vida seçimini değiştirmediği kesim dosyasından kontrol edildi.
- **Alındı:** Bosch Professional GSB 18V-65 matkap, 9.990 TL (internet fiyatıyla karşılaştırıldı). Einhell kampanya seti reddedildi (fırçalı motor, zayıf).
- **Ölçüldü (3 fotoğraftan):** birçok perde ucu yuva ucundan 0,3–1,2 mm taşıyor, sol ve sağ eşit değil.
- Plan: kumpasla her kenardan 3,00 mm'de banda çizgi çiz, düz eğeyle uçları yerinde eğele, üst köşeyi yuvarla, 1000 ile parlat. Beklenen asimetri ≤ 0,3 mm (8. perde ~0,45).
- Japon yapıştırıcısı perdenin üstünden taç altına çekilmedi. Arkadan denendi, o da olmadı. Karar: perdeleri tırtılları tutuyor; japon sadece eğelemeden **sonra**, her perde ucuna iğne ucuyla.
- Klavye kenarlarını perde uçlarına kadar zımparalama önerisi **reddedildi**: 3 mm'lik kenar şeritleri boydan boya yuvalı klavyeyi bir arada tutuyor.
- **Yapıştırıldı (kart 26-2), ~21:00:** klavye sapa.
  - Tarak kuru denendi, rahat oturdu.
  - Tarak yuvasında pişirme kâğıdına sarılı yuva dolgusu.
  - Hizalama: 6 uzun (12 mm) + 2 kısa (6 mm) kavela.
  - Takoz 1'in altında pişirme kâğıdı.
  - 3 işkence (orta, kafa ucu, gövde ucu) + aralarda ağırlık.
  - Kenarların çoğundan tutkal taştı, birkaç yerden az.
- Kafa arkası plakası perde düzlemeden sonra (27-P → 27-K).

## 18 Kasım, Çarşamba

- Plan: işkenceleri sök, yuva dolgusunu çıkar, kenarlarda aralık var mı bak, perde uçlarını eğele, uçlara japon, aynı düzenle 3 fotoğraf çek ve yeniden ölç. Sonuç bu notlar yazılırken yoktu (**açık**).
- Proje toparlandı: bekleyen işler konu konu commit edildi, kesim üreteci `tools/bass/` modüllerine bölündü (çıktılar birebir aynı), perde fotoğraf ölçümü `tools/perde_analiz.py` oldu, kılavuza kart 26-U ve vida satırları yazıldı, bu üç geçmiş belgesi eklendi. Depo GitHub'a özel olarak gönderildi.

---

## Açık işler (18 Kasım)

- Perde ucu eğeleme, uçlara japon, perde düzleme (27-P), kafa arkası plakası (27-K).
- E telinde milde sargı yeri az: ~1,1 tur, en az 1,5 isteniyor. Kilit sargının tezgâh denemesi yapılmadı. Gerekirse kafa arkası plakası 27-K'den önce inceltilir.
- Tel bastırıcı (A ve D teli sıfır perdeye zayıf basıyor) alınmadı.
- Arka kapak ve manyetik kapak vidaları, askı pimleri, matkap uçları.
- Pleksi vida deliği (~3,85 mm) ve tarak tel payı denenmedi.
- Boya kararı: şeker elma sprey mi, hediye edilecek kişi mi boyayacak.
- Kafadaki isim seçilmedi.
- Elektronik: preamfi yapılmadı. Jak, ses düğmesi ve piezo sonra (kart S-1, S-2, S-3).
- Lazerin gücü doğrulanmadı.
- Deneme parçaları (mini gövde, deneme sapı, deneme kartı) annemde.
- Kılavuzda kalanlar: LaserWork dersleri (24-1), renkli vernik (25-2), 27-K hizalama, pleksi lazer ayarları.
