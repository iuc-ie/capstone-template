# [Proje Adı]

> Tek cümlelik özet: hangi iş problemini, hangi firma/sektör için, hangi sonuçla çözdü.

![tekrarlanabilirlik](https://img.shields.io/badge/tekrarlanabilirlik-hedef-important) ![lisans](https://img.shields.io/badge/lisans-MIT-blue) `capstone-2026`

## 1. Problem / İş Bağlamı
[Çözülen gerçek problem, firmanın ihtiyacı ve iş değeri. 2-3 cümle.]

## 2. Ekip ve Ortaklar
- **Öğrenci(ler):** Ad Soyad (GitHub / LinkedIn)
- **Danışman:** Unvan Ad Soyad
- **Sektör Ortağı:** Firma adı (izin yoksa: "Anonim — perakende sektörü")
- **Yıl / Dönem:** 2026 Bahar

## 3. Yöntem
[Kullanılan yaklaşım: model/algoritma, kütüphaneler, veri boyutu. Kısa ve teknik.]

## 4. Kurulum
```bash
git clone https://github.com/iuc-ie/[repo-adi].git
cd [repo-adi]
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## 5. Çalıştırma
```bash
python src/make_sample_data.py            # sentetik örnek veri üretir
jupyter nbconvert --execute notebooks/main.ipynb
```

## 6. Sonuç / Etki
[SAYISAL metrik: "MAPE 0.42 → 0.18", "fire %X azaldı", "~Y TL tasarruf potansiyeli".]

## 7. Veri / Gizlilik Notu
> Bu repoda **ham firma verisi bulunmaz.** Kod, gerçek şemayı taklit eden **sentetik/anonim örnek veriyle** (`data/`) uçtan uca çalışır. Gerçek veri firmaya aittir; KVKK ve ticari sır kapsamında paylaşılamaz. Veri sözlüğü: `data/data_dictionary.md`.

## 8. Lisans ve Atıf
- **Kod:** MIT Lisansı (bkz. `LICENSE`)
- **Veri:** Firmaya aittir, lisans kapsamı dışıdır (bkz. `NOTICE.md`)
