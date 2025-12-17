# 🚀 Panduan Deploy Aplikasi Streamlit ke Internet

## 📋 Apa yang Kita Butuhkan?

Sebelum mulai, pastikan kamu punya:
- ✅ Akun **GitHub** (gratis, buat di [github.com](https://github.com))
- ✅ **3 File** yang sudah siap:
  - `app.py` - File aplikasi Streamlit
  - `requirements.txt` - Daftar library yang dibutuhkan
  - `train.csv` - Dataset untuk machine learning

## 📦 File-File yang Dibutuhkan

### 1️⃣ app.py
File utama aplikasi Streamlit yang berisi kode Python.

### 2️⃣ requirements.txt
File ini berisi daftar library yang akan diinstall otomatis saat deploy. Contoh isi:
```
streamlit
pandas
numpy
scikit-learn
matplotlib
seaborn
```

### 3️⃣ train.csv
Dataset yang digunakan untuk training model machine learning.

---

## 🌐 Cara Deploy ke Internet (Streamlit Cloud)

### 📌 STEP 1: Upload ke GitHub

#### A. Buat Repositori Baru di GitHub

1. **Login ke GitHub**
   - Buka [github.com](https://github.com)
   - Login dengan akun kamu

2. **Buat Repository Baru**
   - Klik tombol **"+"** di pojok kanan atas
   - Pilih **"New repository"**

3. **Isi Detail Repository**
   - **Repository name**: `mobile-price-prediction` (atau nama lain yang kamu mau)
   - **Description**: "Aplikasi prediksi harga smartphone menggunakan Streamlit"
   - **Public** atau **Private**: Pilih **Public** (agar bisa dideploy gratis)
   - ✅ Centang **"Add a README file"** (opsional)
   - Klik **"Create repository"**

#### B. Upload File ke GitHub

**Cara 1: Upload via Web Browser (Paling Mudah untuk Pemula)**

1. **Di halaman repository yang baru dibuat**, klik **"Add file"** → **"Upload files"**

2. **Drag & Drop** atau klik **"choose your files"**
   - Pilih ketiga file: `app.py`, `requirements.txt`, `train.csv`

3. **Scroll ke bawah**
   - Tulis commit message: "Initial commit - Upload aplikasi"
   - Klik **"Commit changes"**

**Cara 2: Upload via Git Command Line (Untuk yang sudah terbiasa)**

```bash
# 1. Buka Terminal/Command Prompt di folder project kamu
cd /Users/macbook/Documents/Diptyo

# 2. Inisialisasi Git
git init

# 3. Tambahkan semua file
git add app.py requirements.txt train.csv

# 4. Commit
git commit -m "Initial commit - Upload aplikasi"

# 5. Hubungkan ke GitHub (ganti USERNAME dan REPO-NAME)
git remote add origin https://github.com/USERNAME/REPO-NAME.git

# 6. Push ke GitHub
git branch -M main
git push -u origin main
```

---

### 📌 STEP 2: Deploy ke Streamlit Cloud

1. **Buka Streamlit Cloud**
   - Kunjungi [share.streamlit.io](https://share.streamlit.io)
   - Atau langsung ke [streamlit.io/cloud](https://streamlit.io/cloud)

2. **Login dengan GitHub**
   - Klik **"Continue with GitHub"**
   - Authorize Streamlit untuk akses repository kamu
   - Ikuti instruksi login

3. **Create New App**
   - Klik tombol **"New app"** atau **"Create app"**

4. **Konfigurasi App**
   
   **Deploy an app**:
   - **Repository**: Pilih repository yang tadi kamu buat (contoh: `username/mobile-price-prediction`)
   - **Branch**: `main` (biasanya sudah otomatis terisi)
   - **Main file path**: `app.py`
   
   **App settings** (Opsional):
   - **App URL**: Bisa custom atau biarkan default
   
5. **Deploy! 🚀**
   - Klik tombol **"Deploy!"**
   - Tunggu 1-3 menit sambil Streamlit menginstall dependencies

6. **Aplikasi Sudah Online!**
   - Setelah selesai, kamu akan mendapat URL seperti:
   ```
   https://username-mobile-price-prediction-app-xyz123.streamlit.app
   ```
   - Link ini bisa dibagikan ke siapa saja!

---

## 🎯 Cara Update Aplikasi

Jika kamu mau update kode atau fitur baru:

### Via GitHub Web:
1. Buka repository di GitHub
2. Klik file yang mau diubah (misalnya `app.py`)
3. Klik ikon **pensil** (Edit)
4. Ubah kodenya
5. Scroll ke bawah, tulis commit message
6. Klik **"Commit changes"**
7. **Streamlit akan otomatis redeploy** dalam 1-2 menit!

### Via Git Command Line:
```bash
# 1. Edit file app.py atau file lainnya
# 2. Setelah selesai edit:

git add .
git commit -m "Update: tambah fitur baru"
git push

# Streamlit akan otomatis redeploy!
```

---

## ⚙️ Troubleshooting

### ❌ Error: "ModuleNotFoundError: No module named 'xxx'"

**Penyebab**: Library belum ditambahkan di `requirements.txt`

**Solusi**:
1. Buka file `requirements.txt` di GitHub
2. Edit file (klik ikon pensil)
3. Tambahkan nama library yang kurang (misal: `pandas`)
4. Commit changes
5. Streamlit akan redeploy otomatis

### ❌ Error: "FileNotFoundError: train.csv"

**Penyebab**: File `train.csv` tidak ada di repository atau path salah

**Solusi**:
1. Pastikan `train.csv` sudah diupload ke GitHub
2. Di kode `app.py`, pastikan path benar:
   ```python
   df = pd.read_csv('train.csv')  # Bukan './train.csv' atau path lain
   ```

### ❌ App Loading Terus-Terusan

**Solusi**:
1. Cek log error di Streamlit Cloud (ada tombol "Manage app" → "Logs")
2. Biasanya ada syntax error atau missing library
3. Fix error, push ke GitHub, tunggu redeploy

### ❌ "Your app is over the resource limit"

**Penyebab**: App menggunakan terlalu banyak memori (limit gratis: ~1GB)

**Solusi**:
- Kurangi ukuran dataset
- Optimize kode
- Upgrade ke Streamlit Cloud paid plan (jika perlu)

---

## 🔗 Sharing Aplikasi Kamu

Setelah deploy sukses, kamu bisa:

1. **Share Link** ke teman, dosen, atau social media
2. **Embed di Website** dengan iframe
3. **Tambahkan ke Portfolio** GitHub/LinkedIn

Contoh link yang akan kamu dapat:
```
https://username-mobile-price-prediction-app-xyz123.streamlit.app
```

---

## 📊 Monitoring Aplikasi

Di Streamlit Cloud Dashboard, kamu bisa:
- ✅ Lihat berapa banyak visitor
- ✅ Check status app (running/sleeping)
- ✅ Lihat logs untuk debugging
- ✅ Restart app jika perlu
- ✅ Delete app jika sudah tidak dipakai

---

## 💡 Tips & Best Practices

### 1. Gunakan .gitignore
Buat file `.gitignore` untuk file yang tidak perlu diupload:
```
# .gitignore
__pycache__/
*.pyc
.DS_Store
.env
*.ipynb_checkpoints
```

### 2. Gunakan Secrets untuk API Keys
Jika ada API key atau password:
1. **JANGAN** tulis langsung di kode!
2. Gunakan Streamlit Secrets:
   - Di dashboard Streamlit, klik app → Settings → Secrets
   - Tambahkan key-value pairs
   - Akses di code: `st.secrets["API_KEY"]`

### 3. Optimize Loading Time
```python
# Gunakan cache untuk data yang tidak berubah
@st.cache_data
def load_data():
    return pd.read_csv('train.csv')

# Gunakan cache untuk model training
@st.cache_resource
def load_model():
    model = RandomForestClassifier()
    model.fit(X, y)
    return model
```

### 4. Add Loading Spinner
Beri feedback saat processing:
```python
with st.spinner('Memuat data...'):
    df = load_data()
```

---

## 📚 Resources Tambahan

- [Streamlit Documentation](https://docs.streamlit.io)
- [Streamlit Community Forum](https://discuss.streamlit.io)
- [Streamlit Gallery](https://streamlit.io/gallery) - Lihat contoh app lain
- [GitHub Guides](https://guides.github.com) - Belajar Git & GitHub

---

## ✅ Checklist Deploy

Sebelum deploy, pastikan:

- [ ] File `app.py` sudah jalan di local (`streamlit run app.py`)
- [ ] File `requirements.txt` berisi semua library yang dipakai
- [ ] File `train.csv` ada dan path-nya benar
- [ ] Tidak ada hardcoded path (seperti `/Users/nama/...`)
- [ ] Tidak ada API key atau password di kode
- [ ] Code sudah di-test dan tidak ada error

---

## 🎉 Selesai!

Selamat! Aplikasi kamu sudah online dan bisa diakses dari mana saja! 🚀

**Hasil akhir:**
- ✅ Aplikasi live di internet 24/7
- ✅ Bisa diakses siapa saja dengan link
- ✅ Gratis (untuk penggunaan normal)
- ✅ Auto-redeploy saat ada update

---

**Happy Deploying! 🎈**

Jika ada pertanyaan, jangan ragu untuk:
- Check dokumentasi Streamlit
- Tanya di forum komunitas
- Tanya ke dosen/teman yang sudah pernah deploy
