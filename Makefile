# Mini bas: dosyaları yeniden üretmek için kısayollar. İlk sefer: make kur
PY := .venv/bin/python

.PHONY: hepsi kesim sayfa kilavuz kur

hepsi: kesim sayfa kilavuz

# cut/: levha başına SVG + DXF (+ cut/r12/ eski biçim DXF), PNG önizleme, RAPOR.md. olcumler.toml değişince çalıştır.
kesim:
	$(PY) tools/cutfiles.py

# docs/seker-elma-mini-bas.html (Türkçe ana sayfa) ve docs/candy-apple-mini-bass.html (İngilizce ilk sayfa)
sayfa:
	$(PY) tools/build_page.py

# docs/yapim-kilavuzu.html ve docs/arsiv/GECE-NOTU-22-EKIM.html (yazdırmak için)
kilavuz:
	$(PY) tools/build_guide.py

kur:
	python3 -m venv .venv
	$(PY) -m pip install -r requirements.txt
