# Refleksi

1. Prompt singkat di Langkah 1 menghasilkan kode dasar yang hanya membaca berkas tanpa logika rekap pendapatan maupun penyimpanan JSON. Prompt lengkap di Langkah 2 jauh lebih tepat sasaran karena menyertakan konteks mata kuliah, contoh baris data, batasan pustaka bawaan, dan target keluaran. Bagian yang paling mengubah hasil adalah rincian struktur data beserta kewajiban encoding UTF-8 dan format ringkasan.json.

2. Kesalahan seperti pemecahan kolom yang keliru pada nilai ber-koma di K02 dan K04 sering tidak memicu error sintaks langsung. Perbedaan encoding seperti cp1252 pada tanda pisah K03 dan absennya ensure_ascii=False pada JSON juga mudah lolos dari pemeriksaan sekilas. Tanpa membaca Modul 12 dan menjalankan percobaan di Langkah 3, cacat tersebut berisiko baru ketahuan setelah dikumpulkan.
