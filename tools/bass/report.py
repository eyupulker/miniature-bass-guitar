"""cut/RAPOR.md: laser settings, what is on each sheet, the numbers to cut by hand and the check results."""
from .acrylic import ROOF, saddle_height
from .checks import zero_fret_angles
from .settings import ACTION, FRET_H, G, KA, KNOT, KNOT_LEN, KP, LEFT, NAME, OUT, ROD, S, T
from .shapes import (
    BRIDGE_BACK, BRIDGE_FWD, COMB_X, DOT_FRETS, FB_END, FB_TAIL, FX, HEAD_T, hw, NUT, ROD_X0, ROD_X1, ROD_Y,
    SLOT_EDGE, tuner_hole_d)


def report(sheets, parts, results):
    est = [k for k in ("levha", "kontrplak", "pleksi", "lazer_kontrplak", "lazer_pleksi", "teller", "perde_teli", "cubuk", "kavela", "burgu")
           if not S[k].get("olculdu")]
    L = ["# Kesim dosyaları · rapor", "",
         f"Üretildi: `tools/cutfiles.py` · el: **{'solak' if LEFT else 'sağ elle'}** · isim: **{NAME or '(yok, şablon üretilmedi)'}**", ""]
    if est:
        L += ["## ⚠️ Tahmini değerler", "",
              "Bu bölümler henüz ölçülmedi (`olcumler.toml` içinde `olculdu = false`). "
              "Dosyalar bu tahminlerle üretildi; **ölçmeden son kesimi yapma.** Deneme dosyaları (`00-…`) tahminle de kesilebilir.", "",
              "- " + ", ".join(f"`{k}`" for k in est), ""]
    L += ["## Lazer ayarı", "",
          "| Renk | Ne | Sıra |", "|---|---|---|",
          "| 🔵 mavi `#0000FF` | kazıma çizgisi (yazı, durma çizgisi, tarama): **çizgi modu** (LightBurn *Line*, RDWorks *Cut*), **düşük güç, kesmeden** | 1 |",
          "| 🟣 mor `#FF00FF` | iç kesimler (delik, yuva, kanal) | 2 |",
          "| 🔴 kırmızı `#FF0000` | dış kesim (parçanın kenarı) | 3, en son |", "",
          "⚠️ **Mavi katmanı *Fill* ya da *Scan* (tarama/doldurma) moduna alma.** Kapalı mavi çizgilerin (durma çizgisi, resim alanı çerçeveleri, daireler) "
          "içi dolu yakılır; A'nın ön yüzü ve resim alanları gider. Kazıma tırnağa takılmayan, kahverengi bir çizgi olsun (~0,05–0,1 mm): "
          "bazı çizgiler sapın ve kafanın vernikli arka yüzünde kalıyor, sonunda zımparayla silinecek.", "",
          "Her dosyanın SVG ve DXF hali var, ikisi de aynı. LaserWork/RDWorks DXF'i **File → Import** ile alır (Open yalnız `.rld` açar), LightBurn ikisini de açar. "
          "Açılmazsa `cut/r12/` içindeki eski biçim (R12) DXF'i dene. "
          "Ölçek **mm, 1:1**. İçeri alınca bir parçanın ölçüsünü kumpasla kontrol et (örneğin deneme kartı 175 × 110 mm).", "",
          "⚠️ **LaserWork/RDWorks: Handle → Cut optimize → *Order of layer* işaretli olsun.** İşaretsizken lazer katman sırasına bakmadan "
          "5 cm'lik şeritlerle kesiyor; parçanın dış hattı delikleri kesilmeden kesilip parça düşüyor (25 Ekim deneme kesiminde oldu).", "",
          "**Başlangıç noktası:** dosyalarda köşe artısı yok, işin çerçevesi parçalar kadar. Kafayı plakanın köşesine (kenarlardan 1–2 cm içeri) getir, "
          "panelde **Origin**, sonra **Frame** ile çerçevenin plakanın üstünde kaldığını gör. "
          "**Deneme dosyasını (`00-deneme-kontrplak`) ayrı bir yedek plakada kes**, levha 2'nin plakasında değil. "
          "Plakayı tablaya düz bastır (kesim yolunun dışındaki köşelere ağırlık). **Kesim bitince plakayı oynatma:** önce parçaların düştüğüne bak, "
          "düşmeyen varsa aynı başlangıç noktasıyla kırmızı katmanı bir kez daha çalıştır.", "",
          f"Kullanılan kerf: kontrplak **{KP:.2f} mm**, pleksi **{KA:.2f} mm**. Parçalar bu kadar büyük çizildi, delikler bu kadar küçük.", ""]
    L += ["## Dosyalar ve kesim sırası", ""]
    for sh in sheets:
        L.append(f"### `{sh.name}` · {sh.title}")
        L.append("")
        L.append(f"![{sh.name}]({sh.name}.png)")
        L.append("")
        L.append("| Parça | Adet | Ne için | Yüz |")
        L.append("|---|---|---|---|")
        counts, order = {}, []
        for part, x, y, rot in sh.items:
            if part.name not in counts:
                order.append(part)
            counts[part.name] = counts.get(part.name, 0) + 1
        for part in order:
            face = "—"
            if part.etch or part.texts:
                if part.material == "ply":
                    face = "kazıma yüzü yukarı = gitarın ARKASI" if part.face == "back" else "kazıma yüzü yukarı = ön"
                elif part.face == "back":
                    face = "yazı alt yüzde kalır"
            L.append(f"| {part.name} | {counts[part.name]} | {part.note} | {face} |")
        L.append("")
    zs = 6 * T + FRET_H + 2 * ACTION
    L += ["## Sayılar", "",
          f"- Kontrplak {T:.2f} mm → gövde {5 * T:.1f} mm, sap derinliği {3 * T:.1f} mm (klavye dahil, perdesiz), kafa {2 * T:.1f} mm, burgu yerinde kafa arkası plakasıyla {HEAD_T:.1f} mm.",
          f"- Sap çubukları: **2 × {ROD_X1 - ROD_X0 - 1:.0f} mm** kes (kanal {ROD_X1 - ROD_X0:.0f} mm), çap {ROD} mm, merkezleri sap ekseninden ±{ROD_Y:g} mm.",
          f"- Kavela: gövde pimi 3 × {5 * T - 1:.0f} mm (kumpasla işaretle); klavye noktası {len(DOT_FRETS)} × {2 * T:.0f} mm (A'ya da girer) + 2 × {T:.0f} mm (12. perde, sadece klavye) + 6 × {T:.0f} mm geçici (perde basarken nokta deliklerine, kart 25-4). Nokta parçalarını kavela şablonu verir.",
          "- Tarak telleri yana dizer; yuvalarının üstü açık, teli aşağı tutmaz. Teli sıfır perdeye burgudaki en alt sargı bastırır "
          "(sargılar aşağı doğru, burcun üstüne kadar). Bastırma açısı: "
          + ", ".join(f"{'EADG'[k]} {a:.1f}°" for k, a in enumerate(zero_fret_angles()))
          + ". A ve D için tel bastırıcı (string tree): sıfır perdeden ~20 mm geride, orta çizgide.",
          f"- Köprü ayar aralığı: kuyruğa doğru {BRIDGE_BACK:g} mm, sapa doğru {BRIDGE_FWD:g} mm (şablondaki çentikler).",
          f"- Burgu deliği: {tuner_hole_d():.1f} mm" + (" (öncü delik, burgu ölçülünce büyür)" if tuner_hole_d() == 3.0 else "") + ".",
          f"- Eşik yüksekliği (aksiyon {ACTION:.2f} mm için): {saddle_height() + 0.6:.2f} mm. Set: ±0,5 ve ±1,0 mm, yani 12. perdede ±0,25 ve ±0,5 mm.",
          f"- Tel altı yüksekliği eşikte {zs:.1f} mm (gövde üstünden {zs - 5 * T:.1f} mm).",
          f"- Köprü plakaları vidalarla tutulur, yapıştırılmaz. Eğim seti −4…+4 mm (E ucu G ucuna göre geride).",
          f"- Tellerin ucundaki pul kullanılmaz. Siyah tutucu ({KNOT:g} × {KNOT_LEN:g} mm) köprünün arka yüzüne yaslanır; "
          f"tel T plakasının arkadaki {ROOF:g} mm'lik şeridinin altından geçip yarıktan eşiğe çıkar.",
          f"- Klavye {FB_TAIL - FB_END:.0f} mm, sıfır perde ile tarak yuvası arası {COMB_X - NUT:.1f} mm.", ""]
    L += ["### Perde boyları (yuva boyu = perde teli boyu)", "", "| Perde | Sıfırdan uzaklık (mm) | Tel boyu (mm) |", "|---|---|---|"]
    for n in range(G["frets"] + 1):
        L.append(f"| {n} | {NUT - FX[n]:.2f} | {2 * (hw(FX[n]) - SLOT_EDGE):.1f} |")
    L += ["", "## Kontroller", ""]
    for status, text in results:
        L.append(f"- {'✅' if status == 'TAMAM' else '❌'} {text}")
    L.append("")
    (OUT / "RAPOR.md").write_text("\n".join(L))
