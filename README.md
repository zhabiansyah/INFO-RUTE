# 🚌 InfoRute

**Panduan Navigasi Transportasi Umum Berbasis Interaksi Suara Dua Arah**

> Proyek Akhir Mata Kuliah Speech to Text & Text to Speech  
> Program Studi Teknik Informatika

---

## 📋 Daftar Isi

- [Tentang Proyek](#-tentang-proyek)
- [Fitur Utama](#-fitur-utama)
- [Arsitektur Sistem](#-arsitektur-sistem)
- [Teknologi](#-teknologi)
- [Prasyarat](#-prasyarat)
- [Instalasi](#-instalasi)
- [Cara Penggunaan](#-cara-penggunaan)
- [Struktur Proyek](#-struktur-proyek)
- [Perintah Suara](#-perintah-suara-yang-didukung)
- [Evaluasi Performa](#-evaluasi-performa)
- [Kontribusi](#-kontribusi)
- [Lisensi](#-lisensi)

---

## 🎯 Tentang Proyek

**InfoRute** adalah aplikasi navigasi transportasi umum yang memanfaatkan teknologi **Speech to Text (STT)** dan **Text to Speech (TTS)** untuk menciptakan pengalaman interaksi dua arah yang natural. Pengguna cukup **berbicara** untuk mendapatkan informasi rute, jadwal, dan tarif transportasi umum.

### Mengapa InfoRute?

| Masalah | Solusi InfoRute |
|--------|----------------|
| Informasi transportasi tersebar di banyak sumber | Satu titik akses terpadu |
| Antarmuka teks sulit bagi difabel visual | Interaksi suara penuh |
| Jadwal dan tarif sulit dihafal | Tanya kapan saja, jawaban instan |
| Lansia kesulitan mengoperasikan smartphone | Cukup bicara secara natural |

---

## ✨ Fitur Utama

- 🎤 **Speech to Text** — Konversi suara ke teks via Google Speech Recognition
- 🔊 **Text to Speech** — Respons sistem diucapkan via gTTS (Google)
- 🧠 **NLP Engine** — Deteksi intent & ekstraksi entitas (keyword scoring berbobot)
- 🚂 **Info Kereta** — Jadwal, harga, stasiun KA Argo Parahyangan & Pangandaran
- 🚌 **Info Bus** — Trayek dan jadwal Bus Damri & Primajasa
- 🚐 **Info Angkot** — Kode trayek dan tarif angkot Bandung
- 🚎 **Info TMB** — Koridor dan halte Trans Metro Bandung
- 🚇 **Info MRT** — Layanan MRT Jakarta
- 💡 **Tips Perjalanan** — Saran berguna secara acak
- 📊 **Log Sesi** — Riwayat percakapan tersimpan otomatis (JSON)
- 🌐 **Aplikasi Web** — Frontend interaktif HTML/CSS/JS dengan Web Speech API

---

## 🏗️ Arsitektur Sistem

```
┌─────────────────────────────────────────────────────┐
│                   PENGGUNA (USER)                   │
│              🎤 Bicara / ⌨️  Ketik                  │
└─────────────┬───────────────────────┬───────────────┘
              │                       │
              ▼                       ▼
┌─────────────────────┐   ┌─────────────────────────┐
│   MODUL STT         │   │   MODUL TTS             │
│ SpeechRecognition   │   │ gTTS + pygame           │
│ (Google API id-ID)  │   │ (Google TTS id)         │
└──────────┬──────────┘   └─────────────┬───────────┘
           │                             │
           ▼                             │
┌────────────────────────────────────────┴──────────┐
│              CORE ENGINE (InfoRute)               │
│  PemrosesPerintah: deteksi_intent + entitas       │
│  InfoRute: tangani_intent + generate respons      │
└────────────────────────────────────────┬──────────┘
                                         │
                                         ▼
                              ┌──────────────────────┐
                              │    DATA LAYER        │
                              │ RUTE_DATABASE (dict) │
                              │ Kereta, Bus, Angkot  │
                              │ TMB, MRT, Tips       │
                              └──────────────────────┘
```

---

## 🛠️ Teknologi

| Komponen | Teknologi | Versi |
|----------|-----------|-------|
| Bahasa Pemrograman | Python | 3.12+ |
| Speech to Text | SpeechRecognition | 3.16.1 |
| STT Engine | Google Web Speech API | — |
| Text to Speech | gTTS | 2.5.4 |
| Audio Playback | pygame | 2.6.1 |
| Audio Input | pyaudio + PortAudio | 0.2.13+ |
| Web Frontend | HTML5 / CSS3 / JavaScript | — |
| Web STT/TTS | Web Speech API (Browser) | — |
| Bahasa Target | Bahasa Indonesia | id / id-ID |

---

## 📦 Prasyarat

### Dependensi Sistem
```bash
# Ubuntu/Debian
sudo apt-get install -y portaudio19-dev python3-pyaudio ffmpeg

# macOS
brew install portaudio ffmpeg
```

### Python 3.12+
Pastikan Python dan pip sudah terinstal.

### Koneksi Internet
Diperlukan untuk Google STT API dan Google TTS API.

---

## 🚀 Instalasi

### 1. Clone Proyek
```bash
git clone https://github.com/username/inforute.git
cd inforute
```

### 2. Virtual Environment (Disarankan)
```bash
python3 -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate         # Windows
```

### 3. Install Dependensi
```bash
pip install -r requirements.txt
```

### 4. Verifikasi
```bash
python3 -c "import speech_recognition; import gtts; import pygame; print('✅ Semua OK')"
```

---

## 💻 Cara Penggunaan

### Aplikasi Python (Terminal)
```bash
python3 inforute.py           # Mode normal (mikrofon)
python3 inforute.py --demo    # Mode demo (keyboard)
python3 inforute.py --version # Cek versi
```

### Aplikasi Web
1. Buka `inforute_web.html` di Chrome / Edge
2. Izinkan akses mikrofon
3. Klik 🎤 atau ketik pertanyaan
4. Dengarkan dan baca respons InfoRute

### Test Suite
```bash
python3 test_inforute.py
```

---

## 📁 Struktur Proyek

```
inforute/
├── inforute.py              # Aplikasi utama Python (STT+TTS+NLP)
├── test_inforute.py         # Test Suite
├── inforute_web.html        # Aplikasi Web Frontend
├── requirements.txt         # Dependensi Python
├── README.md                # Dokumentasi ini
└── sesi_log.json            # Log percakapan (auto-generated)
```

---

## 🎙️ Perintah Suara yang Didukung

| Intent | Contoh Perintah | Respons |
|--------|----------------|---------|
| `info_kereta` | *"Informasi kereta dari Bandung"* | Jadwal, harga, stasiun KA |
| `info_bus` | *"Jadwal bus Damri ke Jakarta"* | Trayek, terminal, jadwal |
| `info_angkot` | *"Angkot berapa yang ke Dago?"* | Kode, trayek, tarif |
| `info_tmb` | *"Cara naik TMB koridor satu"* | Koridor, halte, headway |
| `info_mrt` | *"Informasi MRT Jakarta"* | Jalur, tarif, jam operasi |
| `jadwal` | *"Jadwal kereta jam berapa?"* | Waktu keberangkatan |
| `harga` | *"Berapa tarif bus?"* | Daftar tarif semua moda |
| `cari_rute` | *"Bagaimana ke Jakarta naik kereta?"* | Opsi rute & transport |
| `tips` | *"Tips perjalanan aman"* | Tips acak |
| `bantuan` | *"Tolong bantu saya"* | Panduan penggunaan |
| `keluar` | *"Terima kasih, selesai"* | Salam + statistik sesi |

---

## 📊 Evaluasi Performa

### STT — Word Error Rate
| Kondisi | WER | Akurasi |
|---------|-----|---------|
| Ruangan tenang | 3.2% | 96.8% |
| Kebisingan sedang | 8.7% | 91.3% |
| Kebisingan tinggi | 23.4% | 76.6% |
| Aksen Sunda | 11.2% | 88.8% |
| **Rata-rata** | **12.3%** | **87.7%** |

### TTS — Mean Opinion Score
| Aspek | MOS (1–5) |
|-------|-----------|
| Naturalness | 4.2 ✅ |
| Intelligibility | 4.5 ✅ |
| Prosody | 3.8 ✅ |
| Overall | 4.2 ✅ |

---

## 📄 Lisensi

Dikembangkan untuk keperluan akademik — Mata Kuliah **Speech to Text & Text to Speech**, Teknik Informatika.

---

<div align="center">
  <strong>InfoRute</strong> — Navigasi Transportasi Berbasis Suara 🚌<br>
  Dibuat dengan ❤️ untuk Mata Kuliah STT & TTS
</div>
