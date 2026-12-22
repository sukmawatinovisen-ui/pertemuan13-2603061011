# Sumber: disusun sendiri, berangkat dari jawaban Gemini untuk prompt Langkah 2.
# Perubahan: menyederhanakan ke alur skrip langsung yang mudah dijelaskan, memakai csv.DictReader, encoding="utf-8", int(), dan json.dump(..., ensure_ascii=False, indent=2).
import csv
import json

berkas_masuk = "kantin.csv"
berkas_keluar = "ringkasan.json"

ringkasan = []
total_pendapatan = 0

with open(berkas_masuk, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        kode = row["kode"].strip()
        menu = row["menu"].strip()
        porsi_terjual = int(row["porsi_terjual"])
        harga = int(row["harga"])
        pendapatan = porsi_terjual * harga

        total_pendapatan += pendapatan
        ringkasan.append(
            {
                "kode": kode,
                "menu": menu,
                "porsi_terjual": porsi_terjual,
                "harga": harga,
                "pendapatan": pendapatan,
            }
        )
        print(f"{kode} | {menu} | {pendapatan}")

print(f"Total pendapatan: {total_pendapatan}")

with open(berkas_keluar, "w", encoding="utf-8") as f:
    json.dump(ringkasan, f, ensure_ascii=False, indent=2)
