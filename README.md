# 🔐 TAMA LOCKFILE

<p align="center">
  <b>ADVANCED FILE ENCRYPTION SYSTEM</b><br>
  AES-256-GCM SECURITY
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Encryption-AES--256--GCM-success?style=for-the-badge">
  <img src="https://img.shields.io/badge/Platform-Termux-black?style=for-the-badge">
  <img src="https://img.shields.io/badge/Version-1.0.0-purple?style=for-the-badge">
</p>

<p align="center">
  **Developed by Tama-ID**
</p>

---

## 📌 ABOUT

**TAMA LOCKFILE** adalah program Python untuk mengenkripsi dan mendekripsi berbagai jenis file menggunakan algoritma AES-256-GCM.

Program ini dirancang agar dapat dijalankan melalui Termux dengan tampilan terminal berwarna dan sistem menu interaktif.

### ✨ FEATURES

- 🔐 AES-256-GCM Encryption
- 🔓 File Decryption
- 🛡️ Password Protection
- 🔑 PBKDF2-SHA256 Key Derivation
- 📁 Support berbagai jenis file
- 🎨 Colorful Terminal Interface
- 📊 Encryption Progress Bar
- 🔄 Original File Preservation
- 📦 Encrypted File Extension `.tama`

### 📱 SUPPORTED FILES

TAMA LOCKFILE dapat mengenkripsi berbagai jenis file, termasuk:

- TXT
- JPG / JPEG
- PNG
- MP4
- MKV
- PDF
- ZIP
- HTML
- CSS
- JS
- PY
- Dan berbagai format file lainnya.

---

## ⚙️ INSTALLATION TERMUX

Ikuti langkah berikut untuk memasang TAMA LOCKFILE.

### 1. Update Termux

```bash
pkg update && pkg upgrade -y
```

### 2. Install Requirements

```bash
pkg install python git -y
```

### 3. Install Cryptography

```bash
pip install cryptography
```

### 4. Clone Repository

```bash
git clone https://github.com/rhmdprtma/lockfile.git
```
### tambahan

```bash
pkg install mpv -y
curl -L -o sound.mp3 https://raw.githubusercontent.com/rhmdprtma/lockfile/main/sound.mp3
```

### 5. Masuk Folder

```bash
cd lockfile
```

### 6. Jalankan Program

```bash
pip install -r requirements.txt
```

### 7. Jalankan Program akhir

```bash
python lock.py
```

---

## 🚀 HOW TO USE

Setelah menjalankan:

```bash
python lock.py
```

Akan muncul menu utama TAMA LOCKFILE.

### 🔒 ENCRYPT FILE

1. Pilih menu `01`.
2. Masukkan lokasi file.
3. Buat password.
4. Konfirmasi password.
5. Tunggu proses enkripsi selesai.

Contoh:

```text
LOCKFILE:// 01

File location: rahasia.txt

Create password:
Confirm password:

[✓] ENCRYPTION SUCCESSFUL!
```

Hasil:

```text
rahasia.txt.tama
```

### 🔓 DECRYPT FILE

1. Pilih menu `02`.
2. Masukkan lokasi file `.tama`.
3. Masukkan password yang benar.
4. Tunggu proses dekripsi selesai.

Contoh:

```text
LOCKFILE:// 02

Encrypted file: rahasia.txt.tama

Enter password:

[✓] DECRYPTION SUCCESSFUL!
```

File akan dikembalikan ke nama aslinya.

---

## 📂 ACCESS STORAGE AND FILES

Untuk mengakses file di penyimpanan Android:

```bash
termux-setup-storage
```

Contoh lokasi file di folder Download:

```bash
~/storage/downloads/rahasia.txt
```

Gunakan lokasi tersebut saat program meminta lokasi file.

---

## 🔐 SECURITY INFORMATION

TAMA LOCKFILE menggunakan:

| Component | Technology |
|---|---|
| Encryption | AES-256-GCM |
| Key Derivation | PBKDF2-SHA256 |
| Key Length | 256-bit |
| Random Salt | 16 Bytes |
| Authentication | GCM |

**IMPORTANT:**

- Gunakan password yang kuat.
- Jangan membagikan password kepada orang lain.
- Simpan backup file asli.
- Jangan menghapus file asli sebelum memastikan hasil enkripsi dapat dibuka.
- Password yang hilang tidak dapat dipulihkan.
- Upload hanya file terenkripsi ke repository publik, bukan file asli atau password.

---

## 👨‍💻 DEVELOPER

**Rahmad Pratama**

- Brand: Tama-ID
- GitHub: [@rhmdprtma](https://github.com/rhmdprtma)
- Repository: [TAMA LOCKFILE](https://github.com/rhmdprtma/lockfile)

---

<p align="center">
  **TAMA LOCKFILE**
  <br>
  Securing Your Files, Protecting Your Privacy.
  <br><br>
  © 2026 Rahmad Pratama | Tama-ID
</p>
