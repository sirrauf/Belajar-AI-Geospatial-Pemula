# Belajar GeoMetry GeoPandas Pemula

Dokumentasi resmi untuk proyek pembelajaran dasar **GeoPandas** menggunakan Python dengan struktur Object-Oriented Programming (`class` dan `def`).

- **Program Name:** Belajar GeoMetry GeoPandas Pemula
- **Instructor Tech:** Ananda Rauf Maududi
- **Learning Date:** 08 December 2026
- **File Utama:** [`belajar_geometry_geopandas.py`](belajar_geometry/belajar_geometry_geopandas.py)

---

## Table of Contents

- [1. Deskripsi Singkat](#1-deskripsi-singkat)
- [2. Persyaratan Sistem](#2-persyaratan-sistem)
- [3. Cara Membuat Virtual Environment (venv)](#3-cara-membuat-virtual-environment-venv)
- [4. Cara Mengaktifkan Virtual Environment (venv)](#4-cara-mengaktifkan-virtual-environment-venv)
- [5. Cara Install Library GeoPandas dan Dataset GeoPandas Menggunakan pip install](#5-cara-install-library-geopandas-dan-dataset-geopandas-menggunakan-pip-install)
- [6. Cara Menjalankan Program](#6-cara-menjalankan-program)
- [7. Penjelasan Hasil Kode Running](#7-penjelasan-hasil-kode-running)
- [8. Penjelasan Fungsi Seluruh Kode](#8-penjelasan-fungsi-seluruh-kode)
- [9. Troubleshooting Umum](#9-troubleshooting-umum)

---

## 1. Deskripsi Singkat

Program [`belajar_geometry/belajar_geometry_geopandas.py`](belajar_geometry/belajar_geometry_geopandas.py) bertujuan untuk mempelajari dasar pemuatan data spasial (geospasial) di Python menggunakan library `geopandas` dan `geodatasets`. Kode ini menggunakan pendekatan berbasis objek (`class ContohDatasetPeta`) untuk mengambil dataset peta batas wilayah New York (*New York Borough Boundaries* / `nybb`) dan menampilkannya dalam bentuk `GeoDataFrame`.

---

## 2. Persyaratan Sistem

Pastikan perangkat sudah memiliki:
- **Python** (teruji pada `Python 3.14.6`)
- **pip** (package manager bawaan Python)
- **Koneksi internet** (diperlukan saat menginstal library melalui `pip` dan saat `geodatasets` mengunduh dataset `nybb` untuk pertama kali)

---

## 3. Cara Membuat Virtual Environment (venv)

Virtual environment (`venv`) digunakan agar library proyek terisolasi dan tidak bercampur dengan instalasi Python global.

1. Buka terminal (PowerShell / Command Prompt) dan masuk ke folder proyek:
   ```cmd
   cd "C:\Users\NFI\Downloads\PunyaRauf\Data file belajar AI Geospatial Engineer GeoPandas PyGIS ArchGIS"
   ```

2. Buat virtual environment bernama `venv`:
   ```cmd
   python -m venv venv
   ```
   > **Catatan:** Perintah di atas akan membuat folder `venv/` di dalam direktori proyek Anda.

---

## 4. Cara Mengaktifkan Virtual Environment (venv)

Setelah folder `venv` dibuat, aktifkan sesuai terminal yang Anda gunakan:

### Windows PowerShell (Direkomendasikan di VS Code / Windows)
```powershell
.\venv\Scripts\Activate.ps1
```
> Jika muncul error kebijakan eksekusi (*ExecutionPolicy*), jalankan perintah berikut sekali saja di PowerShell:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

### Windows Command Prompt (CMD)
```cmd
venv\Scripts\activate.bat
```

### Git Bash (Windows)
```bash
source venv/Scripts/activate
```

### Linux / macOS
```bash
source venv/bin/activate
```

Jika berhasil aktif, nama `(venv)` akan muncul di awal baris terminal Anda, misalnya:
```text
(venv) PS C:\Users\NFI\Downloads\PunyaRauf\Data file belajar AI Geospatial Engineer GeoPandas PyGIS ArchGIS>
```

Untuk **menonaktifkan** virtual environment setelah selesai belajar:
```powershell
deactivate
```

---

## 5. Cara Install Library GeoPandas dan Dataset GeoPandas Menggunakan pip install

Pastikan `(venv)` sudah aktif, lalu lakukan instalasi library yang dibutuhkan:

1. **(Opsional) Perbarui `pip` terlebih dahulu:**
   ```cmd
   python -m pip install --upgrade pip
   ```

2. **Install `geopandas` dan `geodatasets`:**
   ```cmd
   pip install -r requirements.txt
   ```
   > **Mengapa `geodatasets` ikut diinstal?**
   > Pada `geopandas` versi modern (`1.x`, termasuk `1.2.1` yang terpasang di proyek ini), dataset bawaan seperti `nybb` telah dipindahkan ke paket terpisah bernama `geodatasets`. Kode `from geodatasets import get_path` membutuhkan paket ini agar bisa berjalan.

   Saat menjalankan `pip install geopandas geodatasets`, `pip` juga otomatis menginstal dependensi penting seperti:
   - `pandas` & `numpy` (pengolahan tabel dan numerik)
   - `shapely` (manipulasi objek geometri seperti Point, Line, Polygon, MultiPolygon)
   - `pyogrio` (mesin pembaca/penulis file vektor spasial seperti Shapefile, GeoJSON, GeoPackage)
   - `pyproj` (pengelolaan sistem koordinat / CRS)
   - `pooch`, `requests` (pengunduhan dan caching dataset oleh `geodatasets`)

3. **Verifikasi hasil instalasi:**
   ```powershell
   pip list
   ```
   Pastikan `geopandas` dan `geodatasets` sudah terdaftar di output `pip list`.

---

## 6. Cara Menjalankan Program

Dengan `venv` aktif di folder proyek, jalankan perintah:
```powershell
python .\belajar_geometry\belajar_geometry_geopandas.py
```

Atau tanpa aktivasi manual `venv`, langsung panggil Python di dalam `venv`:
```powershell
.\venv\Scripts\python.exe .\belajar_geometry\belajar_geometry_geopandas.py
```

---

## 7. Penjelasan Hasil Kode Running

### A. Output yang Muncul di Terminal

Saat dijalankan pertama kali (ketika dataset `nybb` belum ada di cache lokal), `geodatasets` akan mengunduh dan mengekstrak file `nybb_16a.zip` ke cache lokal (`AppData\Local\geodatasets\geodatasets\Cache`), kemudian menampilkan hasil program:

```text
------------------------------------------------------------

Program Name: Belajar GeoMetry GeoPandas Pemula
Instructor Tech: Ananda Rauf Maududi
Learning Date: 08 December 2026
------------------------------------------------------------

Success load GeoMetry!
   BoroCode       BoroName     Shape_Leng    Shape_Area                                           geometry
0         5  Staten Island  330470.010332  1.623820e+09  MULTIPOLYGON (((970217.022 145643.332, 970227....
1         4         Queens  896344.047763  3.045213e+09  MULTIPOLYGON (((1029606.077 156073.814, 102957...
2         3       Brooklyn  741080.523166  1.937479e+09  MULTIPOLYGON (((1021176.479 151374.797, 102100...
3         1      Manhattan  359299.096471  6.364715e+08  MULTIPOLYGON (((981219.056 188655.316, 980940....
4         2          Bronx  464392.991824  1.186925e+09  MULTIPOLYGON (((1012821.806 229228.265, 101278...
```

Pada eksekusi berikutnya, file sudah tersimpan di cache sehingga output langsung menampilkan header program hingga tabel `GeoDataFrame`. *(Catatan: Jika jendela terminal berukuran sempit, pandas/geopandas dapat meringkas kolom di tengah menjadi `...` dan menampilkan ringkasan `[5 rows x 5 columns]` di bawah tabel.)*

### B. Arti Setiap Bagian Output

1. **Header Informasi Program:**
   ```text
   ------------------------------------------------------------

   Program Name: Belajar GeoMetry GeoPandas Pemula
   Instructor Tech: Ananda Rauf Maududi
   Learning Date: 08 December 2026
   ------------------------------------------------------------
   ```
   Menampilkan identitas program, instruktur, dan tanggal pembelajaran untuk memperjelas konteks output di terminal.

2. **Pesan Konfirmasi:**
   ```text
   Success load GeoMetry!
   ```
   Menandakan method `muat_dataset()` berhasil mengambil path dataset `nybb` dan membacanya ke dalam objek `GeoDataFrame` tanpa error.

3. **Tabel Data Spasial (`data_peta.head()`):**
   - Baris `0` sampai `4` adalah 5 baris pertama data (dataset `nybb` sendiri memiliki total 5 wilayah/borough di New York City dengan 5 kolom).
   - Secara lengkap, 5 kolom yang ditampilkan pada tabel dataset `nybb` adalah:
     1. `BoroCode` — Kode numerik wilayah (1 = Manhattan, 2 = Bronx, 3 = Brooklyn, 4 = Queens, 5 = Staten Island)
     2. `BoroName` — Nama borough di New York City
     3. `Shape_Leng` — Panjang keliling poligon wilayah
     4. `Shape_Area` — Luas area poligon wilayah
     5. `geometry` — Bentuk geometri spasial bertipe `MULTIPOLYGON` berisi koordinat batas wilayah (menggunakan sistem koordinat proyeksi `EPSG:2263`).

---

## 8. Penjelasan Fungsi Seluruh Kode

Berikut penjelasan lengkap fungsi setiap bagian pada [`belajar_geometry_geopandas.py`](belajar_geometry/belajar_geometry_geopandas.py):

### 1. Import Library (Baris 1–4)
```python
import geopandas
from geodatasets import get_path
```
- `import geopandas`: Memuat library utama **GeoPandas** untuk membaca, mengolah, dan menganalisis data spasial dalam struktur tabel bernama `GeoDataFrame`.
- `from geodatasets import get_path`: Mengimpor fungsi `get_path` dari library `geodatasets` untuk mendapatkan lokasi (*file path*) dataset contoh bawaan (seperti `"nybb"`).

### 2. Header Program & Variabel Informasi (Baris 6–17)
```python
print("------------------------------------------------------------\n")

program_name = "Belajar GeoMetry GeoPandas Pemula"
print("Program Name:", program_name)

instructor_tech = "Ananda Rauf Maududi"
print("Instructor Tech:", instructor_tech)

learn_date = "08 December 2026"
print("Learning Date:", learn_date)

print("------------------------------------------------------------\n")
```
- Variabel `program_name`, `instructor_tech`, dan `learn_date` menyimpan informasi metadata pembelajaran dalam tipe data string (`str`).
- Fungsi `print(...)` mencetak garis pemisah dan isi variabel tersebut ke terminal. Karakter `\n` menambahkan satu baris kosong di bawah garis pemisah.

### 3. Class `ContohDatasetPeta` (Baris 20–33)
```python
class ContohDatasetPeta:
```
- Mendefinisikan cetak biru (*blueprint* / kelas) bernama `ContohDatasetPeta` menggunakan konsep **Object-Oriented Programming (OOP)** untuk membungkus data dan proses pembacaan dataset peta agar rapi dan mudah digunakan ulang.

### 4. Method `__init__` (Baris 21–23)
```python
    def __init__(self, dataset_name="nybb"):
        self.dataset_name = dataset_name
```
- `__init__` adalah **constructor** yang otomatis dijalankan saat objek dari class `ContohDatasetPeta` dibuat.
- Parameter `self` merujuk pada instance objek yang sedang dibuat.
- Parameter `dataset_name="nybb"` memiliki nilai default `"nybb"` (*New York Borough Boundaries*), sehingga jika pengguna tidak mengisi argumen apa pun, program otomatis memakai `"nybb"`.
- `self.dataset_name = dataset_name` menyimpan nama dataset ke dalam atribut objek agar bisa diakses oleh method lain di dalam class.

### 5. Method `muat_dataset` (Baris 25–33)
```python
    def muat_dataset(self):
        path_to_data = get_path(self.dataset_name)
        gdf = geopandas.read_file(path_to_data)
        print("Success load GeoMetry!")
        return gdf
```
- `def muat_dataset(self)`: Method untuk membaca dataset spasial sesuai `self.dataset_name`.
- `get_path(self.dataset_name)`: Mengambil alamat file dataset (jika belum ada di komputer, `geodatasets` mengunduh dan mengekstraknya otomatis ke cache lokal). Mendukung berbagai format spasial seperti Shapefile (`.shp`), GeoJSON (`.geojson`), dan GeoPackage (`.gpkg`).
- `geopandas.read_file(path_to_data)`: Membaca file spasial tersebut secara otomatis dan mengonversinya menjadi objek `GeoDataFrame` yang disimpan ke variabel `gdf`.
- `print("Success load GeoMetry!")`: Menampilkan pesan bahwa proses pembacaan geometri berhasil.
- `return gdf`: Mengembalikan objek `GeoDataFrame` (`gdf`) ke pemanggil method agar datanya dapat diproses atau ditampilkan lebih lanjut.

### 6. Blok Eksekusi Utama `if __name__ == "__main__":` (Baris 36–44)
```python
if __name__ == "__main__":
    peta = ContohDatasetPeta(dataset_name="nybb")
    data_peta = peta.muat_dataset()
    print(data_peta.head())
```
- `if __name__ == "__main__":`: Memastikan blok kode ini hanya dijalankan saat file `belajar_geometry_geopandas.py` dieksekusi langsung (bukan saat diimpor sebagai modul oleh file Python lain).
- `peta = ContohDatasetPeta(dataset_name="nybb")`: Membuat objek (*instance*) bernama `peta` dari class `ContohDatasetPeta`.
- `data_peta = peta.muat_dataset()`: Memanggil method `muat_dataset()` dari objek `peta` dan menyimpan hasil `GeoDataFrame` ke variabel `data_peta`.
- `print(data_peta.head())`: Memanggil method `.head()` untuk menampilkan **5 baris pertama** tabel beserta kolom geometrinya di terminal.

---

## 9. Troubleshooting Umum

- **`ModuleNotFoundError: No module named 'geopandas'` atau `'geodatasets'`**
  - Pastikan `venv` sudah aktif sebelum menjalankan skrip (`(venv)` terlihat di terminal).
  - Jalankan `pip install geopandas geodatasets` di dalam `venv`.
- **Error `Activate.ps1 cannot be loaded because running scripts is disabled` di PowerShell**
  - Jalankan `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`, lalu coba aktifkan `venv` kembali.
- **Gagal mengunduh dataset `nybb`**
  - Saat pertama kali dijalankan, `get_path("nybb")` memerlukan koneksi internet untuk mengunduh file arsip `nybb_16a.zip`. Pastikan koneksi internet aktif pada pemanggilan pertama.
