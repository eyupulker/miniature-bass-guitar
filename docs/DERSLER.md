# Ters gidenler ve dersler

Bu dosya mini basın yapımında ters giden işleri, sebeplerini ve şimdi nasıl yaptığımızı toplar.
Son güncelleme: 18 Kasım 2026

Her madde: **ne oldu** → neden → şimdi ne yapıyoruz. Tarihler 2026. Bitmemiş olanlar **açık**.

## Ölçü ve malzeme

- **Teller tahminin ~1,5 katı kalın çıktı (27 Ekim).** E 5,03 / A 4,73 / D 4,02 / G 3,16 mm; tahmin 3,2 / 2,8 / 2,4 / 2,0 idi. Üretici çap vermiyor, tahmin metal tele göre yapılmıştı. Burgu yarığı (2,35), tarak ve köprüdeki düğüm cebi tutmadı. → Pleksi tel gelmeden kesilmedi. Köprü yeniden çizildi, burguda kilit sargı.
- **Burgu kafaya uymadı (25 Ekim).** Üretici çizimine göre 12 mm kafa ve ince bir pul yeter sanılıyordu. Gerçekte burç 14,40 mm'de dibe oturuyor, iki katlı kafa (11,64) sıkılmıyordu. → Kafa arkasına üçüncü kat. Ders: parça elde ölçülmeden kesim dosyası kesinleşmez.
- **Burgu üreticinin dediğinden ağır:** 55 değil 62,5 g. → Her parça tartılır. Denge yine rahat.
- **"6 mm" kontrplak 5,52–6,06 mm çıktı.** Üç plaka (12, 15, 16) düzensiz. → Her plaka 3 yerden ölçülür. Dosyalar ortalamaya (5,82) göre çizilir. Düzensizler ana parçaya kullanılmaz.
- **Plakalara numara değil ölçü yazılmıştı (25 Ekim).** Atölyede hangi plakanın hangisi olduğu ölçüden bulundu. → Plakaya numara da yaz.
- **"2,8 mm" pleksi 2,95 ve ~2,80 çıktı (16 Kasım).** İki levha aynı değil. → Kesilecek levha ölçülür; öteki kesilecekse `olcumler.toml` önce değiştirilir, dosyalar yeniden üretilir.
- **Kavelalar düzensiz (5,9–6,0).** → Delik 5,9 çizildi, kalın gelen kavela zımparalanır.
- **Kavela miktarı az yazılmıştı.** Liste ~25 cm diyordu; deneme parçalarıyla en az 31 cm gerekiyordu.
- **Gövde pimi boyu iki yerde farklı:** kart 25-3 29 mm, rapor 28 mm. → Rapor esas (5 × kontrplak − 1). Kart 18 Kasım'da düzeltildi.
- **Bianca vernik "su itici".** Mühür için olmaz: üstüne bant ve sonraki kat tutmaz. → Mühür için mat ve mumsuz vernik. Rich mat alındı; mum içerip içermediği bilinmiyor, önce artık parçada denenecek (**açık**). Bianca sadece klavyede.
- **Kauçuk telde A ve D sıfır perdeye zayıf basıyor (~1°).** Taraktaki yuvaların üstü açık, teli aşağı tutmaz. → Tel bastırıcı önerildi, alınmadı (**açık**).
- **E telinde milde sargı yeri az (~1,1 tur).** Kalın tel, kısa mil. → Kilit sargı denenecek; olmazsa kafa arkası plakası inceltilir (**açık**).

## Lazer ve LaserWork

- **Program yanlış varsayılmıştı.** RDWorks ya da LightBurn ve SVG sanılıyordu. Atölyede LaserWork V6 var; SVG almıyor, "Open" yalnız `.rld` açıyor. → DXF, **File → Import** ile. 16 Kasım'da Ctrl+I çalışmadı, araç çubuğundaki Import simgesi çalıştı. R12 DXF yedek olarak duruyor.
- **Katman ayar penceresi açılmadı (25 Ekim).** Lazer bilgisayara bağlı değildi. → Önce USB'yi tak, LaserWork'ü yeniden aç, makine açık olsun.
- **Atölyenin varsayılan katman ayarları karışıktı.** → Her işte üç katmana bak: mavi kazıma, mor iç kesim, kırmızı dış kesim.
- **Parçalar delikleri kesilmeden düştü (DENEME2).** "Order of layer" işaretsizdi; lazer katman sırasına bakmadan 5 cm'lik şeritlerle kesti. → Handle → Cut optimize → Order of layer işaretli. Raporda uyarı var. Pleksi gününde Path optimize kapalıydı.
- **Köşe artıları işin çerçevesini büyüttü.** → Artılar kaldırıldı. İş çerçevesi parçalar kadar; kafa plakanın köşesine, panelde Origin, sonra Frame.
- **Lazer hafızası doluydu.** "File download success" dedi ama dosyayı saklamadı. Panel bir menüdeyken ya da USB gevşekken "Communication Error!" çıktı. → Eski dosyaları sil, panel ana ekranda, USB takılı. İşi isimle gönder (LEVHA1, PLEKSI2).
- **A ile B'nin alt kısmı tam kesilmedi.** Sebebi kayda geçmedi. → Plaka oynamadıysa sadece kırmızı katmanı tekrar kes. Oynadıysa alttan bıçak. Zımpara yok, parça incelir.
- **Test edilecek malzemeler atölyeye götürülmedi (25 Ekim).** Perde teli, burgu, M5 çubuk yoktu; yuvalar hesapla seçildi. → Deneme gününe, kartta denenecek her parçayı götür.
- **Deneme parçaları atölyede kaldı.** Mini gövdede tutkal süre denemesi yapılamadı. → Kesimden sonra eve gidecekleri listele.
- **Deneme kartında etiket yuvarlanmıştı (16 Kasım).** 2,55 "2,6" yazıyordu. → İki ondalık.
- **Kerf için deliği ölçmek.** 20 mm'lik kare yerine deliği (20,24) ölçmek kerfi ters gösterir. → Düşen parçayı ölç. Üreteç saçma değerde durur ve bunu söyler.
- **Mavi katman Fill/Scan modunda olsaydı** kapalı çizgilerin içi yanardı. Kesimden önce yakalandı. → Mavi her zaman çizgi (Cut) modunda, düşük güç.
- **Odak.** Paneldeki Focus tuşu sensör ister. → Elle Z↑/Z↓, uçtan malzemeye ~7 mm.
- **Lazerin gücü hâlâ bilinmiyor.** → Ayarlar deneme kartıyla bulunuyor. Etiket bir dahaki ziyarette okunacak (**açık**).

## Tedarik ve alışveriş

- **Tek günde dükkândan alma planı tutmadı (22 Ekim).** Sadece tutkal, epoksi, kumpas, japon alındı. Bauhaus'ta huş yalnız 9 mm marin; Taksim'de tel yok. → Önce telefonla stok sor; internet ve dükkân birlikte.
- **İnternet kontrplakında kusur riski.** Yorumlarda eğrilik, çatlak, eksik ölçü: iki plakadan biri ~1/4 ihtimalle bozuk. → Yerelden alındı.
- **Kontrplakçı partinin tamamını sattı.** 16 plaka, 5.600 TL; bas 2 plaka kullanıyor. → Maliyete 700 TL yazılıyor, gerisi yedek.
- **Burgu stoğu güvenilmez.** 2+2 setler tükenmiş, sitedeki stok bilgisi çelişkili. Bir ilan "bas burgusu" diye mandolin burgusuydu. → Dükkânı ara, tek tek sol ve sağ al, tartmalarını iste.
- **Burgu paketlerinde sol/sağ yazmıyor.** → Arkadan bakınca kulak yönüne göre ayrıldı, bantla işaretlendi.
- **Dolu alüminyum çubuk yoktu**, sadece boru. → M5 gijon.
- **Pleksi ne Bauhaus'ta ne annemde vardı.** Alımı 23 Ekim'den 16 Kasım'a kaydı; köprü ve tarak bekledi. → Kritik malzeme ilk gün alınır.
- **Evde işkence yoktu (25 Ekim gecesi).** Bilgisayar kasasının ağırlığı tutkal için çok az. → 26 Ekim'de 6 F-işkence.
- **MDF tahta yoktu.** Kitaplık rafları kullanıldı; iki rafın kalınlığı farklı (18,42 / 18,15). → Fark kâğıtla dolduruldu.
- **Vidalar bulunamadı.** 2,5 × 8 Bauhaus'ta yok, önerilen kutu havşa başlıydı, SPAX 3 × 10 yoktu. → DIN 7981 yuvarlak başlı sac vidası. Havşa ve "M" ile başlayan makine vidası alınmaz.
- **Kampanya matkabı.** Einhell seti fırçalı ve zayıftı. → Bosch GSB 18V-65 alındı, fiyatı internetle karşılaştırıldı.

## Tutkal ve montaj

- **Gövdede tutkal fazla taştı (26 Ekim, aşama 1).** → Tek yüze ince kat, damar görünsün. Taşan tutkal lastikleşince (20–30 dk) kazınır.
- **Uzun boynuzda 1 ile 2 arası açık kaldı.** Boynuz işkencelerden uzaktı ve raflardan taşıyordu. → Tamir edildi. Aşama 2'de işkence 3 boynuzun ortasına (~30 cm), raflar gövdeye ortalı. Sıkınca kenar çizgilerine bak.
- **Burgu delikleri A ile B arasında 1,4–1,6 mm kaydı.** Hizalama pimlerinin hepsi kuyruk tarafında; pim deliğindeki boşluk kafayı oynatıyor. İşkenceler de kısa süre sökülmüştü. → B'den eğelendi. Kafa arkası plakası (27-K) burgu boynuyla ve kalem çizgileriyle hizalanacak.
- **Tutkal ıslakken işkence sökülünce katmanlar geri kaydırılamadı.** → Sıktıktan sonra sökme; kontrolü sıkılıyken yap.
- **Pres takozunun katları yapıştırırken kaydı.** Zararsız: sadece alt yüzü iş görüyor.
- **Tarak yuvasına tutkal dolabilirdi.** → Klavye yapıştırırken yuvaya kâğıda sarılı yuva dolgusu. Tarak ya da eşik konmaz: taşar, takoz havada kalır.
- **Nokta deliklerinin dibine tutkal kaçarsa kavela taşar.** → B'nin üstünde o 6 nokta tutkalsız bırakıldı.
- **Klavye 3 işkence + ağırlıkla yapıştırıldı (17 Kasım).** Kart 5–6 işkence diyor. Sonuç işkenceler sökülünce görülecek (**açık**).

## Perde işi

- **İşkenceyle düzletme tutmadı.** Hazır perdeler kavisli; metal yaylanıp kavisine dönüyor. → Elle bük. Hedef: 4 kat A4 (~0,4 mm) uçların altına girmesin. Ters kavis tek kötü durum.
- **"Işık geçmeyecek kadar düz" hedefi çok zordu.** → 0,4 mm yeter. Kalan farkı pres takozu ve perde düzleme (27-P) alır.
- **Elle kesilen boylar eşit çıkmadı.** Uçlar yuvadan 0,3–1,2 mm taşıyor, sol ve sağ farklı. → Tek tek söküp kısaltmak yerine yerinde eğeleme: kenardan 3,00 mm'de bant çizgisi, düz eğe, üst köşeyi yuvarla, 1000 ile parlat.
- **Japon yapıştırıcısı taç altına çekilmedi.** Taç sıkı, yapıştırıcı orta kıvamlı. Arkadan da olmadı: diş ~1,5 mm derin, altında ~4 mm boş yuva var, ahşap emdi. → Perdeyi tırtılları tutuyor. Japon eğelemeden sonra, her uca iğne ucuyla.
- **Kılavuzdaki japon sırası yanlıştı.** Takoz perdenin iki yanını örttüğü için sıkılıyken sürülemez. → Takozu kaldır, sür, kâğıt ve takozla 1 dakika sık. 17 Kasım'da boydan boya japon tümden bırakıldı (üstteki madde).
- **Klavye kenarlarını zımparalamak önerildi.** Reddedildi: 3 mm kenar şeritleri boydan boya yuvalı klavyeyi tutuyor.
- **Perde yuvalarında lazer yanığı kaldı.** Klavyeyi vurarak temizlemek yok. → Üfle, diş fırçası, bıçak ucu.
- **Bazı perdelerde küçük bombe kaldı.** Işık geçmiyor. → Perde düzleme (27-P) alacak.

## Asistanın yanlış önerileri

| Tarih | Asistan ne dedi | Doğrusu |
|---|---|---|
| 15 Eki | Proje sayfasını internette yayınladı | Kaldırılması istendi. Kural: hiçbir şey yayınlanmaz, her şey yerelde |
| 15 Eki | Araştırmada oturum açık tarayıcıyı kullandı | Sürprizi bozacak iz kalıyor. Sonra hep izole, gizli pencere |
| 15 Eki | Uzun açıklamanın ardından soru penceresi açtı, açıklama kayboldu | Düz metinle sor |
| 22 Eki | "Burgu mili enine delikli olmalı" | Tepeden yarıklı da olur (`1e21cee`) |
| 22 Eki | Marin kontrplak "kömürleşir" | Abartılıydı. Asıl sorun 9 mm olmasıydı |
| 24 Eki | 5.600 TL'nin hepsi bas maliyetine yazıldı | 700 TL (2 plaka) |
| 24 Eki | Kılavuzda karton düz tahtanın üstüne | Gövdenin altına |
| 24 Eki | M5 çelik çubuk dengeyi bozar | Model: +49 g, sorun yok |
| 24–25 Eki | Üretici çiziminden "12 mm kafa + ince pul yeter", sonra "öne 4,5 mm halka" | İkisi de yanlış. Halka sargıyı yükseltir. Çözüm: üçüncü kat |
| 25 Eki | "Basımız Kala U-Bass'tan uzun" | ~3,7 cm kısa |
| 25 Eki | Dosyalar RDWorks/LightBurn ve SVG için | LaserWork V6, DXF Import |
| 26 Eki | Mühür için parlak vernik de olur | Mat ve mumsuz olmalı |
| 26 Eki | Gövde pimi 29 mm | 28 mm |
| 26 Eki | Katman fotoğrafını ters okudu | Kullanıcı düzeltti, düzen doğruydu |
| 27 Eki | Burgu deliği: önce "sadece A'yı eğele", sonra "ikisini yarı yarıya", ölçü hedefleriyle | Hedefler tutmadı. Göz kararı, sadece B |
| 27 Eki | "Burgular A'nın deliğine oturuyor" | Boyun A'ya ~0,4 mm giriyor; A'yı öndeki burç sıkıyor |
| 3 Kas | "Perde için vernik 24 saat sertleşmeli" | Takoz tacın üstüne basar; 8–12 saat sonra tırnak testi yeter |
| 3 Kas | Perdeyi işkenceyle düzlet | Metal yaylanıyor; elle |
| 3 Kas | Kart 25-4: takoz sıkılıyken japon sür | İmkânsız; sıra düzeltildi |
| 3 Kas | "Maske levhası sadece sprey için" | Perde arası maskeler de o levhada |
| 16 Kas | Eşik "~37 × 7 mm" | 62 × 10–12 mm |
| 17 Kas | Japonu arkadan sür | Olmadı. Uçlara, eğelemeden sonra |
| 17 Kas | Önce japon, sonra eğele | Önce eğele: eğe japonlu ucu keser |
| 17 Kas | "Mini eğe seti gerekir" | Eğe sap boyunca gidiyor; eldeki düz eğe yeter |

## Süreç ve takvim

- **10 günlük takvim çok sıkıydı.** 1 Kasım tutmadı. → 24 Ekim'de esnek hedefe geçildi; kesin şart "çalınabilir". Kılavuzdaki gün başlıkları hâlâ eski takvime göre; kartlar sırayla izleniyor.
- **Kesim günü 24'ten 25'e kaydı.** Levha 1 burguların ölçülmesini bekledi. Doğru karar: kafa sorunu kesimden önce çıktı.
- **Aynı klasörde birden çok asistan oturumu çalıştı.** 25 Ekim'de biri, öteki dosyayı düzenlerken düzenlemeye başladı. → Biri çalışırken öteki yalnız okur. Commit kullanıcı isteyince, main'de.
- **25 Ekim'den sonra commit atılmadı.** Köprü, teller, pleksi, tarak ve kılavuz değişiklikleri üç hafta commit dışında kaldı. → 18 Kasım'da konu konu commit edildi, depo GitHub'a özel olarak gönderildi. Bundan sonra her iş günü sonunda commit.
- **Kılavuz geride kaldı.** 18 Kasım'da pim 28 mm, vida satırları, perde ucu eğeleme ve japon yöntemi (kart 26-U, 25-4) yazıldı. LaserWork dersleri, renkli vernik, 27-K hizalaması ve pleksi ayarları hâlâ yazılmadı (**açık**).
- **DXF'lerde sadece tarih değişiyordu.** Dosyalar yeniden üretilince değişmeyen levhalar da "değişti" görünüyordu. → 18 Kasım'dan beri DXF'ler sabit tarihle yazılıyor; bir dosya ancak çizimi değişince değişir.
- **4–15 Kasım iş durdu.** Pleksi alınamadı, perdeler japonsuz bekledi.
- **İnce düzeltmeler yordu.** → En az iş planı: önce perde oturuyor mu, görünüş sonra. 0,3–0,5 mm fark tel takılınca fark edilmez.
- **Sürpriz korunuyor.** Evde ekranda resim açılmıyor, bildirimler nötr, alışveriş bağlantıları gizli pencerede.
- **Lazeri yalnız makinenin başındaki kişi panelden başlatır** (Origin → Frame → Start).
