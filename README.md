# Website-Katalog-Sederhana-dengan-Django

- Nama: Amirul Mirdas
- NIM: 2308107010070

## Penjelasan Singkat
Proyek ini dibuat untuk memenuhi tugas mata kuliah praktikum proyek perangkat lunak. dengan sebuah platform katalog sederhana untuk produk parfum.

### Cara menjalankan:
1. Buat virtual environment dengan cara : `python -m venv <nama_virtualenv>`
2. Aktifkan virtual environment: `source <nama_virtualenv>/bin/activate` (untuk Windows, gunakan `.\<nama_virtualenv>\Scripts\activate`)
3. Install dependensi: `pip install -r requirements.txt`
4. Jalankan migrasi database: `python manage.py migrate`.
5. Jalankan server pengembangan: `python manage.py runserver`.
6. Buka browser dan akses http://127.0.0.1:8000 untuk melihat aplikasi.
7. untuk melihat produk, buka http://127.0.0.1:8000/produk/
8. untuk melihat detail produk, buka http://127.0.0.1:8000/produk/<id_produk>/
9. untuk melihat kontak, buka http://127.0.0.1:8000/kontak/
