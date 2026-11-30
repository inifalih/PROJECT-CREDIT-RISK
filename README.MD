# Credit Risk Data Platform: Validasi Kualitas Data, Karantina Anomali & Pemantauan Gagal Bayar

Aplikasi observabilitas data platform dan analisis risiko kredit berbasis Python dan Streamlit menggunakan `credit_risk_dataset.csv` (32.581 rekaman).

## Problem Utama
- **Kualitas Data Mentah:** Dari 32.581 baris data mentah, terdapat 165 duplikat baris, 5 anomali usia (123–144 tahun), 2 anomali lama kerja, serta nilai kosong pada `loan_int_rate` (3.116 baris) dan `person_emp_length` (895 baris).
- **Tata Kelola & Tindak Lanjut:** Belum adanya jalur karantina anomali dengan alasan pelanggaran yang jelas, penyamaran data sensitif nasabah, serta daftar rekomendasi tindakan otomatis.

## Hasil Utama
- **Pipeline Data Quality & Governance:** Mengarantina 172 baris bermasalah (`quarantine_credit_errors`), mempertahankan 32.409 baris tervalidasi (`curated_credit_mart`), menerapkan tokenisasi ID (`APP-...`), imputasi median per grade ber-flag, penyamaran pendapatan kuartil, fitur *Perlu Tindakan*, serta ekspor CSV.
- **Temuan Risiko Kredit:** Tingkat gagal bayar rata-rata 21,87% pada data bersih, dengan lonjakan tajam mulai **Grade D (59,0%) hingga Grade G (98,4%)** serta saat rasio cicilan terhadap pendapatan melewati **30% (68,9%–74,2%)**.

## Cara Menjalankan
```bash
pip install -r requirements.txt
streamlit run app.py