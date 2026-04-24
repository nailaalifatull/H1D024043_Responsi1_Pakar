# Sistem Pakar Diagnosis Kelelahan 

## Identitas Mahasiswa
- **Nama**: Naila Alifatul
- **NIM**: H1D024043
- **Shift Baru**: Shift D
- **Shift KRS**: Shift H

## Penjelasan Sistem
Sistem Pakar Diagnosis Kelelahan adalah sebuah aplikasi berbasis web yang dirancang untuk membantu pengguna mengidentifikasi tingkat kelelahan mereka berdasarkan 20 gejala yang divalidasi. Sistem ini mengelompokkan gejala ke dalam tiga kategori utama: **Fisik**, **Mental**, dan **Perilaku**.

## Metode: Forward Chaining
Sistem ini menggunakan metode **Forward Chaining** (Pelacakan ke Depan). Proses dimulai dari pengumpulan fakta-fakta berupa gejala yang dirasakan oleh pengguna, yang kemudian dicocokkan dengan aturan (rules) dalam basis pengetahuan untuk menarik sebuah kesimpulan akhir mengenai tingkat kelelahan.

## Logika/Rumus Diagnosis
Tingkat kelelahan ditentukan berdasarkan akumulasi jumlah gejala yang dipilih oleh pengguna. Berikut adalah logika inferensi yang digunakan:

| Jumlah Gejala | Kategori Diagnosis | Deskripsi |
| :--- | :--- | :--- |
| 1 - 5 | **Ringan** | Kelelahan tahap awal, butuh istirahat singkat. |
| 6 - 11 | **Sedang** | Kelelahan mulai mengganggu produktivitas. |
| 12 - 20 | **Berat (Burnout)** | Kelelahan kronis, memerlukan penanganan serius/profesional. |

## Struktur Proyek
- `app.py`: File utama Flask yang menangani alur request dan routing aplikasi.
- `logic/expert_engine.py`: Mesin inferensi Forward Chaining dan database basis pengetahuan (20 gejala).
- `templates/index.html`: Antarmuka pengguna dengan sistem navigasi per-slide untuk input gejala.
- `static/style.css`: File styling untuk memberikan tampilan visual yang modern dan responsif.


