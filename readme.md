# Panduan Analisis Data Smartphone - mobile.ipynb

## 📱 Apa itu file ini?

File `mobile.ipynb` adalah sebuah **Jupyter Notebook** yang berisi kode Python untuk menganalisis data spesifikasi smartphone dan memprediksi rentang harga berdasarkan fitur-fiturnya. 

Analisis ini menggunakan dataset yang berisi berbagai informasi seperti:
- Kapasitas baterai (battery_power)
- RAM
- Resolusi kamera
- Ukuran layar
- Dan fitur lainnya

## 🎯 Fungsi dan Kegunaan

File ini melakukan beberapa hal penting:

1. **Membaca dan Membersihkan Data**
   - Memuat file CSV berisi data smartphone
   - Memeriksa apakah ada data yang hilang
   - Membersihkan data yang tidak valid

2. **Analisis Statistik**
   - Menampilkan ringkasan statistik data (mean, median, std, dll)
   - Menghitung korelasi antara RAM dan harga
   - Melakukan uji statistik (T-Test) untuk membandingkan kategori harga

3. **Visualisasi Data**
   - Membuat grafik scatter plot untuk melihat hubungan RAM dengan harga
   - Membuat histogram distribusi kapasitas baterai
   - Visualisasi lainnya untuk memahami pola data

4. **Machine Learning**
   - Melatih model Random Forest untuk klasifikasi harga
   - Memprediksi rentang harga berdasarkan spesifikasi
   - Menampilkan akurasi dan performa model

## 🛠️ Persiapan dan Instalasi

### Langkah 1: Install Python
Pastikan Anda sudah menginstall Python 3.x. Download dari [python.org](https://www.python.org/downloads/)

### Langkah 2: Install Jupyter Notebook
Buka **Terminal** (Mac/Linux) atau **Command Prompt** (Windows), lalu ketik:
```bash
pip install jupyter notebook
```

### Langkah 3: Install Library yang Dibutuhkan
Install semua library yang diperlukan dengan perintah:
```bash
pip install numpy pandas matplotlib seaborn scikit-learn scipy
```

**Penjelasan library:**
- `numpy`: Untuk perhitungan matematika
- `pandas`: Untuk membaca dan mengolah data
- `matplotlib` & `seaborn`: Untuk membuat visualisasi/grafik
- `scikit-learn`: Untuk machine learning
- `scipy`: Untuk analisis statistik

## 📂 File yang Dibutuhkan

Pastikan Anda memiliki file berikut di folder yang sama dengan `mobile.ipynb`:

1. **train.csv** - File dataset yang berisi data training smartphone
   - File ini harus berada di folder yang sama dengan notebook
   - Jika tidak ada, Anda bisa download dataset dari sumber aslinya

## ▶️ Cara Menjalankan

### Metode 1: Menggunakan Jupyter Notebook (Recommended)

1. **Buka Terminal/Command Prompt**
   - Navigasi ke folder tempat file `mobile.ipynb` berada:
   ```bash
   cd /Users/macbook/Documents/Diptyo
   ```

2. **Jalankan Jupyter Notebook**
   ```bash
   jupyter notebook
   ```

3. **Browser akan terbuka otomatis**
   - Anda akan melihat daftar file
   - Klik pada file `mobile.ipynb`

4. **Jalankan Cell**
   - Klik menu **Cell** → **Run All** untuk menjalankan semua kode
   - Atau tekan `Shift + Enter` untuk menjalankan satu cell

### Metode 2: Menggunakan VS Code (Alternatif)

1. Install extension **Jupyter** di VS Code
2. Buka file `mobile.ipynb`
3. Klik **Run All** di bagian atas

### Metode 3: Google Colab (Online, Tanpa Install)

1. Upload file `mobile.ipynb` dan `train.csv` ke Google Drive
2. Buka [Google Colab](https://colab.research.google.com/)
3. Klik **File** → **Upload Notebook**
4. Jalankan cell seperti biasa

## ⚙️ Konfigurasi

### Mengubah File Data

Jika ingin menggunakan dataset lain, ubah baris ini di cell pertama:
```python
data_mobile = pd.read_csv('train.csv', na_values=missing_values)
```
Ganti `'train.csv'` dengan nama file Anda.

### Mengubah Ukuran Grafik

Jika grafik terlalu kecil/besar, ubah nilai `figsize`:
```python
plt.figure(figsize=(14, 7))  # (lebar, tinggi) dalam inch
```

### Mengubah Model Machine Learning

Jika ingin mencoba model lain, ganti baris ini:
```python
model = RandomForestClassifier()
```
Dengan model lain, misalnya:
```python
from sklearn.tree import DecisionTreeClassifier
model = DecisionTreeClassifier()
```

### Menyimpan Hasil

Untuk menyimpan grafik, tambahkan baris ini setelah `plt.show()`:
```python
plt.savefig('nama_file.png')
```

## 📊 Output yang Dihasilkan

Setelah menjalankan notebook, Anda akan mendapatkan:

1. **Tabel statistik** yang menampilkan ringkasan data
2. **Grafik scatter plot** hubungan RAM vs harga
3. **Histogram** distribusi battery power
4. **Hasil analisis statistik**:
   - Korelasi antara variabel
   - T-test comparison
   - Confidence interval
5. **Laporan klasifikasi** model machine learning dengan akurasi

## ❓ Troubleshooting

### Error: "No module named 'pandas'"
**Solusi:** Install library yang kurang:
```bash
pip install pandas
```

### Error: "File not found: train.csv"
**Solusi:** 
- Pastikan file `train.csv` ada di folder yang sama
- Atau ubah path ke lokasi file yang benar:
```python
data_mobile = pd.read_csv('/path/lengkap/ke/train.csv')
```

### Grafik tidak muncul
**Solusi:** Tambahkan di cell pertama:
```python
%matplotlib inline
```

### Kernel mati saat run
**Solusi:** 
- Restart kernel: **Kernel** → **Restart**
- Bisa jadi memori tidak cukup, tutup aplikasi lain

## 📚 Penjelasan Kode Per Cell

### Cell 1: Import Library dan Load Data
- Mengimport semua library yang diperlukan
- Membaca file CSV
- Mengecek data yang hilang

### Cell 2: Visualisasi Data
- Membuat scatter plot RAM vs Price
- Membuat histogram battery power
- Menampilkan statistik deskriptif

### Cell 3: Analisis Statistik
- Menghitung korelasi Pearson
- Melakukan T-test
- Menghitung confidence interval

### Cell 4: Machine Learning
- Split data training dan testing
- Train model Random Forest
- Evaluasi performa model

## 💡 Tips untuk Pemula

1. **Jangan takut error** - Error adalah bagian dari belajar coding
2. **Baca error message** - Error message memberikan petunjuk apa yang salah
3. **Coba modifikasi** - Ubah parameter untuk melihat efeknya
4. **Gunakan print()** - Untuk debug, tambahkan `print()` untuk cek nilai variabel
5. **Simpan sering** - Gunakan **Ctrl+S** atau **Cmd+S**

## 📞 Bantuan Lebih Lanjut

Jika masih bingung:
- Tanya ke dosen/asisten lab
- Cari di Google dengan keyword error message
- Tanya di forum seperti Stack Overflow
- Baca dokumentasi: [Pandas](https://pandas.pydata.org/), [Matplotlib](https://matplotlib.org/)

## 📝 Catatan Penting

- **Backup data** sebelum menjalankan kode
- **Jangan ubah** data asli, buat copy dulu
- **Run cell secara berurutan** dari atas ke bawah
- **Restart kernel** jika ada hasil yang aneh

---

**Dibuat untuk:** Mahasiswa yang baru belajar Data Science  
**Level:** Pemula - Menengah  
**Platform:** Jupyter Notebook / Google Colab  
**Bahasa:** Python 3.x

Selamat belajar! 🚀
