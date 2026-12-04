# Şeker elma mini bas

[English README](../README.md) · [Canlı 3B görünüm](https://ulker.tech/demos/mini-bass/)

Solak ama ters çevrilebilir, çalınabilir bir mini bas gitar. Gövde ve sap lazerde kesilmiş 6 mm huş kontrplaktan (gerçek kalınlık 5,82 mm), köprü ve tarak 2,8 mm siyah döküm pleksiden (ölçülen 2,95 mm); teller poliüretan (Kala Road Toad Pahoehoe, U-Bass teli). Kesimler CO₂ lazerde (BY Lazer FBY100B, LaserWork V6), gerisi elde. Şart olan **çalınabilir** olması.

| | |
|---|---|
| Skala | 508 mm (20"), 20 perde + sıfır perde |
| Boy | ~709 mm |
| Gövde | 5 kat kontrplak, 29,1 mm; sap boydan boya gövdenin içinden geçiyor (A ve B katmanları tek parça) |
| Sap | 2 × M5 gijon (345 mm) epoksiyle gömülü, klavye dahil 17,5 mm |
| Kafa | 2 kat + burgu yerinde 3. kat plaka (17,5 mm), DerJung DJ242B burgular |
| Köprü | vidalı pleksi katlar (taban, K, T), 5 eğim çifti, 5 eşik yüksekliği; tel tutucular köprünün arka yüzüne yaslanır |
| Elektronik | sonra: eşiğin altında piezo şerit (alındı, 58 mm) + elde yapılacak preamfi; çıkış kulaklık ya da bilgisayar |

## Durum (18 Kasım 2026)

**Bitti:** lazer kesimleri (kontrplak levha 1 ve 2, deneme kartları, pleksi), gövde ve sap katmanlarının sap çubuklarıyla birlikte yapıştırılması, klavyenin boyanması, 21 perdenin takılması, klavyenin sapa yapıştırılması (17 Kasım akşamı, kart 26-2).

**Sıradaki** ([yapım kılavuzu](yapim-kilavuzu.md) kartları):

1. İşkenceleri sök, kenarları kontrol et; perde uçları (kart **26-U**: bant çizgisiyle eğeleme, uçlara japon yapıştırıcısı), üç fotoğrafla yeniden ölçüm.
2. Perde düzleme ve parlatma (27-P), kafa arkası plakası (27-K).
3. Şekillendirme: sap arkası, topuk, gövde ve kafa kenarları (27-1 … 28-x).
4. Boya (30-1), montaj, köprü ve oktav ayarı (31-3 … 31-6).
5. Elektronik (S-1 … S-3).

**Açık konular**

- E teline burgu milinde ~1,1 tur yer var, hedef 1,5 (`cut/RAPOR.md`'deki tek ❌). Kilit sargı denemesi yapılacak; kafa arkası plakası ondan sonra.
- Arka kapak ve manyetik kapak vidaları (DIN 7981 2,9 × 13 ve 2,9 × 6,5), küçük HSS uçlar, PH1/PZ2 bits: alınacak.
- Lazerin gücü hiç doğrulanmadı; ayarlar deneme kartlarıyla bulundu.

## Belgeler

| Dosya | Ne |
|---|---|
| [yapim-kilavuzu.md](yapim-kilavuzu.md) | Adım kartları (Alet · Yap · Bitti, eğer · Fazla gittin, eğer). Yazdırmak için `.html`. |
| [alisveris-listesi.md](alisveris-listesi.md) | Alışveriş listesi, nereden, ne kadar, ne alındı. |
| [GUNLUK.md](GUNLUK.md) | Proje günlüğü: 15 Ekim'den bugüne ne yapıldı. |
| [TASARIM-DEGISIKLIKLERI.md](TASARIM-DEGISIKLIKLERI.md) | Tasarım kararları: ne değişti, neden. |
| [DERSLER.md](DERSLER.md) | Ters gidenler ve dersler. |
| [cut/RAPOR.md](../cut/RAPOR.md) | Kesim raporu: lazer ayarı, levhalar, parça listesi, sayılar, perde boyları, kontroller. Üretilir. |
| [olcumler.toml](../olcumler.toml) | Bütün ölçüler ve deneme kartı sonuçları. Kesim dosyaları buradan üretilir. |
| [seker-elma-mini-bas.html](seker-elma-mini-bas.html) | Türkçe proje sayfası: durum, 3B model, levhalar, alışveriş. Üretilir. |
| [burgu-olcum.html](burgu-olcum.html), [perde-olcum.html](perde-olcum.html) | Burgu ve perde teli ölçüm sayfaları (3B model + kontrol listesi). |
| [candy-apple-mini-bass.html](candy-apple-mini-bass.html) | İlk İngilizce tasarım sayfası (15 Ekim tasarımı, Blender görselleri). Üretilir. |
| `docs/arsiv/` | Tarihli notlar: 22 Ekim gece notu, 25 Ekim kesim öncesi inceleme. |
| `docs/gorseller/`, `docs/renders/` | Köprü çizimi, boyut karşılaştırması, resim alanı taslağı; ilk tasarımın Blender görüntüleri. |

## Klasörler

```
olcumler.toml        ölçüler (elle düzenlenir)
geometry/            SR300EB'den çıkarılmış çizim ve mini basın temel geometrisi (JSON)
tools/               üreticiler (aşağıda)
cut/                 lazer dosyaları: levha başına .svg + .dxf, cut/r12/ eski biçim DXF, .png önizleme, RAPOR.md
docs/                kılavuz, liste, sayfalar, günlük
```

## Dosyaları yeniden üretmek

```sh
make kur      # ilk sefer: .venv + requirements.txt (Python 3.12; sistemde DejaVu Sans Bold yazı tipi)
make hepsi    # kesim dosyaları + sayfalar + yazdırılabilir kılavuz
make kesim    # sadece cut/ (olcumler.toml değişince)
```

Kesim dosyaları üretilirken 48 kontrol çalışır (duvar kalınlıkları, vida yerleri, pil, burgu sıkması, tel yolları…), sonuçlar `cut/RAPOR.md`'nin sonunda. DXF'ler sabit tarihli yazılır: bir dosya ancak çizimi değişince değişir.

## Lazer

- Dosya LaserWork'e **File → Import** ile girer (Open sadece `.rld` açar). Açmazsa `cut/r12/` içindeki DXF.
- Renkler: 🔵 mavi kazıma (çizgi modu, düşük güç, önce), 🟣 mor iç kesim, 🔴 kırmızı dış kesim (en son).
- **Handle → Cut optimize → Order of layer** işaretli olsun; yoksa parçalar delikleri kesilmeden düşer.
- Kerf: kontrplak 0,13 mm, pleksi 0,245 mm (deneme kartlarından, `olcumler.toml`).
- Kesimi her zaman makinenin başında, panelden başlat: **Origin → Frame → Start**.

## Kod

| Dosya | Ne yapar |
|---|---|
| `tools/cutfiles.py` | Kesim dosyalarını üretir (`make kesim`). Kod `tools/bass/` paketinde: `settings` (ölçüler, bitmiş ölçüler, giriş kontrolü), `shapes` (temel geometri, ortak şekiller), `text` (yazıyı vektöre çevirir), `part` (Part, Sheet), `wood`, `acrylic`, `masks`, `practice` (parçalar), `layout` (hangi parça hangi levhada), `output` (SVG/DXF/PNG), `checks`, `report`. |
| `tools/build_page.py` | Türkçe ve İngilizce sayfaları şablonlardan (`tools/page_template*.html`) ve tasarımdan üretir. |
| `tools/build_guide.py` | Kılavuzu yazdırılabilir HTML'e çevirir. |
| `tools/perde_analiz.py` | Klavyenin üstten fotoğrafından her perde ucunun yuva ucuna uzaklığını mm olarak ölçer. |
| `tools/trace_sr.py`, `tools/gen_mini.py` | İlk tasarım: Ibanez SR300EB fotoğrafından çizim çıkarır, 0,7 ölçekli mini basın geometrisini (`geometry/mini_geometry.json`) üretir. Yeniden çalıştırılmaz; kesimler bu JSON'a bağlı. |
| `tools/render_bass.py` | İlk tasarımın Blender görüntüleri (`docs/renders/`). |

Koordinatlar mm, önden görünüm: x kuyruktan kafaya, y sayfada aşağı (sağ elle çizilir, solak yapı y'de aynalanır).
