# Gece notu · 22 Ekim, 04:20 → sabah

Günaydın. Gece boyunca incelemedeki maddeler üzerinde çalıştım. Hiçbir şey yayınlanmadı, her şey bu klasörde. Değişiklikleri adım adım görmek istersen klasörde yerel bir git deposu açtım (`git log`), hiçbir yere gönderilmiyor.

## Ne hazır

| Ne | Nerede | Durum |
|---|---|---|
| Alışveriş listesi, düzeltilmiş | [`docs/alisveris-listesi.md`](../alisveris-listesi.md) | Yarın için hazır. Yeni ya da değişen satırlarda 🆕 var. |
| Ölçüm dosyası | [`olcumler.toml`](../../olcumler.toml) | Sayılar tahmin; Cuma akşamı ölçünce dolacak. |
| Kesim dosyası üreticisi | [`tools/cutfiles.py`](../../tools/cutfiles.py) | Çalışıyor. Ölçümleri okuyup bütün levhaları yeniden çiziyor. |
| Kesim dosyaları (SVG + DXF + önizleme) | [`cut/`](../../cut/) | 6 dosya: 2 deneme kartı, 2 kontrplak levha, pleksi, maske. Solak. |
| Kesim raporu | [`cut/RAPOR.md`](../../cut/RAPOR.md) | Parça listesi, lazer renkleri, sayılar, perde boyları, 31 kontrol. Biri ölçüm bekliyor: çubuk A katmanından ince mi (kontrplak ölçülünce düzelir). |
| Önden görünüm | [`cut/onizleme-montaj.png`](../../cut/onizleme-montaj.png) | Solak hali bir bakışta. |
| Yapım kılavuzu (adım kartları) | [`docs/yapim-kilavuzu.md`](../yapim-kilavuzu.md), yazdırmak için [`.html`](../yapim-kilavuzu.html) | Gün gün, her iş için kart. Atölyeye çıktısını götürebilirsin. |
| Türkçe sayfa | [`docs/seker-elma-mini-bas.html`](../seker-elma-mini-bas.html) | Yeni 10 günlük takvim, kesim önizlemesi, 1 Kasım testleri, açık maddeler. |

İngilizce sayfayı 15 Ekim halinde dondurdum; güncel olan Türkçe sayfa.

Kesim dosyalarını ayrıca **bağımsız bir denetimden** geçirdim. 14 sorun buldu, hepsini düzelttim. En önemlileri:
- Deneme dosyasının levhanın yanlış köşesine düşme riski: artık her dosyada aynı köşe artıları var.
- Klavyenin kafa boğazında 1,7 mm taşması.
- Tarak yuvasının iki kez kerf payı alması.
- İsim alanının kafadan taşması.
- Arka kapak vidalarının kenara fazla yakın olması.
- Çubuk kanallarının gövde üstünde açıkta kalması.
- Klavyede perde yuvası uçlarında sadece 1,9 mm kenar şeridi kalması: artık 3 mm.

Katmanların üst üste hizası (pim, burgu, kablo yarığı, noktalar) denetimde 0,04 mm içinde çıktı.

## Bugün (Perşembe) senden gerekenler

1. **Bu notu oku ve aşağıdaki kararlara "tamam" ya da "şunu değiştir" de.** (10 dakika)
2. **DORE'yi ara** (0850 955 77 77): Kala Pahoehoe U-Bass tel seti stokta mı.
3. **Annenle konuş:** Cumartesi 24 uzun bir atölye günü olabilir mi? Ayarları bilen kişi sabah orada olabilir mi? Bir de **lazer programı RDWorks mü LightBurn mü?** (DXF ve SVG ikisi de hazır, sadece hangisini açacağımızı bilelim.)
4. **Kafadaki isim:** karar verince söyle, şablonu üreteyim. Acele değil, Çarşamba sabahına kadar yeter; kafadaki hizalama artıları her durumda kazınıyor.
5. Alışverişe bugün çıkabilirsen her şey bir gün öne kayar, ama şart değil.

## Senin onayını bekleyen kararlar

İncelemedeki "yapıştırınca düzeltilemez" maddeleri kesim dosyalarında çözmek için aldığım kararlar. Hepsi geri alınabilir; üretici dosyada birkaç satır.

| # | Karar | Neden | Eski plandan farkı |
|---|---|---|---|
| 1 | **Arkada vidalı siyah pleksi kapak** (gerçek SR'deki gibi), altında gizli boşluk | Jakın iç somunu, pil ve ses ayarı sonra ancak böyle takılabiliyor. Dolu gövdede ses deliği yok. | Eskiden sadece küçük bir pil kapağı vardı. |
| 2 | **B katmanında iki cep:** pil ve ses ayarı | 9V pil 17,5 mm kalın; ceplerle 24 mm yer var. Düğmenin altında üst kalınlık 6 mm'ye iniyor, potun dişi ancak o zaman yetişiyor. | Yeni. |
| 3 | **Jak deliği sonra, kılavuzla**; kuyruk tapası yok | Tapa boyanın altında ince bir dikiş izi bırakırdı. Kuyruk duvarı sağlam kalıyor; elektronik gelince lazer kesim 4 katlı kılavuzla tam ortadan delinir. O güne kadar orada normal bir askı pimi var (zaten jak da askı pimi işi görüyor). | Eskiden "çıkarılabilir kuyruk tapası". |
| 4 | **Piezo dolgu şeridi yok**: eşikler şimdilik piezosuz yükseklikte | Dolgu şeridi ölçüsü bilinmeyen bir piezoya bağlıydı. Piezo gelince kalınlığını yazarız, yeni eşikler 5 dakikada kesilir. | Eskiden "eşik yuvasında dolgu şeridi". |
| 5 | **Tarak kafada değil, klavyedeki yuvada** | Kafaya yuva açmak boğazı 6 mm'ye düşürüyordu; düşerse oradan kırılırdı. | Yeni. |
| 6 | **Önce perdeler, sonra klavye yapıştırma** | Perdeler düz masada gevşek klavyeye çok daha kolay ve düzgün çakılıyor, yuvalara tutkal kaçmıyor. | Eskiden tersiydi. |
| 7 | **Klavye noktaları = hizalama pimleri** (6 mm kavela tıpalar) | Yapıştırırken klavye kaymıyor; sonra açık renkli nokta olarak kalıyor. Çivi gerekmiyor. | Yeni. 19. perde noktası yok: perde yuvalarına 1,7 mm kalıyordu, çatlardı. |
| 8 | **Perdeler klavye kenarına 3 mm kala bitiyor** | Diş (tang) kesme işi yok, perde uçları ele batmaz. Tel boyları raporda tablo halinde. | Yeni. |
| 9 | **Köprü 3 katlı, sadece vidayla tutuluyor; 5 eğim çifti** | Kauçuk tellerin oktav ayarı tellere göre farklı olabilir. Tek düz eşik ortalamayı tutturur ama dört teli tutturamayabilir. Doğru eğimli kat çifti takılır. Ters çevirince eğim çiftinin aynası kullanılır. | Eskiden tek düz eşik + "simetrik köprü". |
| 10 | **Tek tarak yeter**: ters çevirince aynı tarak döndürülüp takılır | Tarak simetrik bir parça. Yine de yedek bir tane kesiliyor (kırılırsa). | Eskiden "ters sıralı yedek tarak". |
| 11 | **Resim alanları: A 34,6 cm², B 39,4 cm²** | Çizimdeki şekiller; yuvarlatma çizgisinin 1 mm içinde, kapaklara en az 10 mm. Çizimdekinden (35 + 41) biraz küçük. | Küçük kırpma. |
| 12 | **Dolgu astarı + resim alanları boyadan önce verniklenir** | Kontrplak kenarındaki gözenekli kat çizgileri şeker elma parlaklığında görünür. Bant çıplak ahşapta kenardan sızdırır; önce vernik, sonra bant. | Yeni. |

## Bilinen sınırlar

- **Bütün ölçüler tahmin.** Deneme kartları tahminle de kesilebilir, ama son levhalar Cumartesi deneme kartlarından sonra kesilmeli.
- **Lazer gücü ve hızı dosyada yok**, atölyedekiler ayarlıyor. Mavi = hafif çizgi kazıma, kesmeden.
- **DXF ve SVG'yi gerçek RDWorks/LightBurn'de açamadım** (burada yok). Açınca deneme kartının 175 × 110 mm olduğunu kumpasla kontrol et; değilse ölçek yanlış gelmiştir.
- **Blender görselleri ve sayfadaki çizimler sağ elle** ve 15 Ekim halinde (tek düğme vb.). Yapımı etkilemiyor.
- **Denge burgulara bağlı.** Bas burguları ağır; dükkânda tart, hafif olanı al.
- **Takvimde boşluk yok.** Çarşamba akşamı şekillendirme bitmediyse yedek boyaya geç: şeffaf kırmızı ahşap boyası + vernik, bir gün kazandırır. Resim alanları yine maskeli kalır.
- **Fişsiz çalınca sesi kısık olacak** (kauçuk tel, dolu gövde). Amfi gelene kadar böyle. Hediye kartına "amfisi yolda" gibi bir not yakışır.

## Cuma akşamı ölçünce

`olcumler.toml` dosyasını kendin doldurabilirsin, ya da bana şöyle yaz, ben girerim:

```
kontrplak: 5,92 / 5,95 / 5,90
pleksi: 2,95
teller (E A D G): 3,3 / 2,9 / 2,5 / 2,1   uç (düğüm/top): 6,5
perde teli: taç yüksekliği 1,4  taç genişliği 2,6  diş 0,55 (tırtıllı 0,75)
çubuk: 5,98    kavela: 5,95
burgu: burç dış çapı 10,0  ağırlık 85 g
```

Sonra: `.venv/bin/python tools/cutfiles.py` → `cut/` güncellenir, `cut/RAPOR.md` en üstte hâlâ tahmin kalanları listeler.
