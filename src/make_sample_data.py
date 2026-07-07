"""Gerçek şemayı taklit eden küçük sentetik örnek veri üretir.
Kod, gerçek/ham firma verisi olmadan uçtan uca çalışabilsin diye kullanılır."""
import csv, random, datetime, os

random.seed(42)
os.makedirs("data", exist_ok=True)
with open("data/sample_dataset.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ornek_id", "tarih", "deger"])
    d0 = datetime.date(2026, 1, 1)
    for i in range(500):
        w.writerow([1000 + i, d0 + datetime.timedelta(days=i % 180), round(random.gauss(40, 8), 2)])
print("data/sample_dataset.csv üretildi (500 satır, sentetik).")
