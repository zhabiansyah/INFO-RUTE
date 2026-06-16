"""
InfoRute - Panduan Navigasi Transportasi Umum Berbasis Interaksi Suara Dua Arah
Mata Kuliah: Speech to Text & Text to Speech
Author: InfoRute Team
"""

import os
import sys
import time
import json
import speech_recognition as sr
from gtts import gTTS
import pygame
import tempfile
import threading
from datetime import datetime

# ─────────────────────────────────────────────
#  DATA RUTE TRANSPORTASI (Simulasi Database)
# ─────────────────────────────────────────────

RUTE_DATABASE = {
    "bandung": {
        "kereta": [
            {
                "nama": "KA Argo Parahyangan",
                "dari": "Bandung",
                "tujuan": "Jakarta",
                "jadwal": ["06:00", "08:30", "11:00", "14:00", "17:30", "20:00"],
                "harga": "Rp 110.000 - Rp 250.000",
                "durasi": "3 jam 30 menit",
                "stasiun_berangkat": "Stasiun Bandung"
            },
            {
                "nama": "KA Pangandaran",
                "dari": "Bandung",
                "tujuan": "Banjar",
                "jadwal": ["05:30", "09:00", "15:00"],
                "harga": "Rp 45.000 - Rp 90.000",
                "durasi": "4 jam",
                "stasiun_berangkat": "Stasiun Kiaracondong"
            }
        ],
        "bus": [
            {
                "nama": "Bus Damri Bandung-Jakarta",
                "dari": "Bandung",
                "tujuan": "Jakarta",
                "jadwal": ["07:00", "09:00", "11:00", "13:00", "15:00", "19:00", "21:00"],
                "harga": "Rp 70.000 - Rp 120.000",
                "durasi": "3-5 jam",
                "terminal": "Terminal Leuwipanjang"
            },
            {
                "nama": "Bus Primajasa",
                "dari": "Bandung",
                "tujuan": "Tasikmalaya",
                "jadwal": ["06:00", "10:00", "14:00", "18:00"],
                "harga": "Rp 55.000",
                "durasi": "2 jam 30 menit",
                "terminal": "Terminal Cicaheum"
            }
        ],
        "angkot": [
            {
                "kode": "01",
                "trayek": "Cicaheum - Ledeng",
                "tarif": "Rp 5.000",
                "jam_operasi": "05:00 - 21:00"
            },
            {
                "kode": "02",
                "trayek": "Kalapa - Dago",
                "tarif": "Rp 5.000",
                "jam_operasi": "05:00 - 21:00"
            },
            {
                "kode": "10",
                "trayek": "Riung Bandung - Kebon Kalapa",
                "tarif": "Rp 5.000",
                "jam_operasi": "06:00 - 20:00"
            }
        ],
        "tmb": [
            {
                "koridor": "1",
                "trayek": "Cibiru - Cibeureum",
                "tarif": "Rp 4.000",
                "headway": "10-15 menit",
                "halte_utama": ["Cibiru", "Antapani", "Ahmad Yani", "Alun-alun", "Cibeureum"]
            },
            {
                "koridor": "2",
                "trayek": "Leuwipanjang - Dago",
                "tarif": "Rp 4.000",
                "headway": "15-20 menit",
                "halte_utama": ["Leuwipanjang", "BKR", "Alun-alun", "Balai Kota", "Dago"]
            }
        ]
    },
    "jakarta": {
        "mrt": [
            {
                "jalur": "Jalur Utara-Selatan",
                "dari": "Lebak Bulus",
                "tujuan": "Bundaran HI",
                "tarif": "Rp 3.000 - Rp 14.000",
                "jam_operasi": "05:00 - 24:00",
                "headway": "5-10 menit"
            }
        ],
        "krl": [
            {
                "jalur": "Bogor - Jakarta Kota",
                "tarif": "Rp 3.000 - Rp 8.000",
                "jam_operasi": "04:00 - 24:00",
                "headway": "10-15 menit"
            }
        ]
    }
}

TIPS_TRANSPORTASI = [
    "Selalu periksa jadwal terkini di aplikasi resmi atau website operator.",
    "Siapkan kartu transportasi elektronik untuk perjalanan yang lebih mudah.",
    "Datang ke stasiun atau terminal minimal 30 menit sebelum keberangkatan.",
    "Simpan nomor darurat transportasi: KAI 121, Damri 021-5506685.",
    "Gunakan masker dan jaga jarak saat menggunakan transportasi umum.",
    "Cek kondisi cuaca sebelum bepergian untuk antisipasi keterlambatan.",
]


# ─────────────────────────────────────────────
#  MODUL TEXT TO SPEECH (TTS)
# ─────────────────────────────────────────────

class TextToSpeech:
    """Modul Text-to-Speech menggunakan Google TTS (gTTS)"""
    
    def __init__(self, bahasa="id", kecepatan=False):
        self.bahasa = bahasa
        self.kecepatan_lambat = kecepatan
        self.temp_files = []
        
        # Inisialisasi pygame mixer untuk audio playback
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=4096)
        print(f"[TTS] ✓ Sistem Text-to-Speech siap (Bahasa: {bahasa})")
    
    def bicara(self, teks, cetak=True):
        """Konversi teks ke suara dan putar"""
        if cetak:
            print(f"\n🔊 [InfoRute]: {teks}")
        
        try:
            # Generate TTS menggunakan gTTS
            tts = gTTS(text=teks, lang=self.bahasa, slow=self.kecepatan_lambat)
            
            # Simpan ke file temporary
            with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as tmp:
                tmp_path = tmp.name
            
            tts.save(tmp_path)
            self.temp_files.append(tmp_path)
            
            # Putar audio
            pygame.mixer.music.load(tmp_path)
            pygame.mixer.music.play()
            
            # Tunggu sampai selesai
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            
            # Beri jeda kecil
            time.sleep(0.2)
            
        except Exception as e:
            print(f"[TTS Error] {e}")
            print(f"[Fallback] Menampilkan teks saja: {teks}")
    
    def bersihkan(self):
        """Hapus file temporary TTS"""
        pygame.mixer.music.stop()
        pygame.mixer.quit()
        for f in self.temp_files:
            try:
                os.remove(f)
            except:
                pass


# ─────────────────────────────────────────────
#  MODUL SPEECH TO TEXT (STT)
# ─────────────────────────────────────────────

class SpeechToText:
    """Modul Speech-to-Text menggunakan Google Speech Recognition"""
    
    def __init__(self, bahasa="id-ID", timeout=5, phrase_time=8):
        self.bahasa = bahasa
        self.timeout = timeout
        self.phrase_time = phrase_time
        self.recognizer = sr.Recognizer()
        
        # Kalibrasi noise
        self.energy_threshold = 300
        self.recognizer.energy_threshold = self.energy_threshold
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8
        
        print(f"[STT] ✓ Sistem Speech-to-Text siap (Bahasa: {bahasa})")
    
    def dengarkan(self, prompt="Dengarkan..."):
        """Dengarkan input suara dari mikrofon"""
        print(f"\n🎤 [{prompt}] ", end="", flush=True)
        
        try:
            with sr.Microphone() as sumber:
                # Kalibrasi noise ambient
                self.recognizer.adjust_for_ambient_noise(sumber, duration=0.5)
                
                # Dengarkan
                audio = self.recognizer.listen(
                    sumber,
                    timeout=self.timeout,
                    phrase_time_limit=self.phrase_time
                )
            
            print("(memproses...)", end="", flush=True)
            
            # Konversi ke teks
            teks = self.recognizer.recognize_google(audio, language=self.bahasa)
            print(f"\n✅ Anda berkata: \"{teks}\"")
            return teks.lower()
            
        except sr.WaitTimeoutError:
            print("\n⏱ Timeout - tidak ada suara terdeteksi")
            return None
        except sr.UnknownValueError:
            print("\n❓ Suara tidak dapat dikenali")
            return None
        except sr.RequestError as e:
            print(f"\n🌐 Error koneksi STT: {e}")
            return None
        except OSError:
            # Fallback ke input keyboard jika tidak ada mikrofon
            print("\n[Simulasi] Mikrofon tidak tersedia, gunakan keyboard:")
            try:
                teks = input(">>> Ketik input Anda: ").strip().lower()
                return teks if teks else None
            except (EOFError, KeyboardInterrupt):
                return None
    
    def kalibrasi(self):
        """Kalibrasi mikrofon terhadap noise lingkungan"""
        try:
            print("[STT] Kalibrasi mikrofon...")
            with sr.Microphone() as sumber:
                self.recognizer.adjust_for_ambient_noise(sumber, duration=2)
            print(f"[STT] ✓ Threshold noise: {self.recognizer.energy_threshold:.0f}")
            return True
        except OSError:
            print("[STT] ⚠ Mikrofon tidak tersedia - mode keyboard aktif")
            return False


# ─────────────────────────────────────────────
#  MESIN PEMROSESAN BAHASA ALAMI (SEDERHANA)
# ─────────────────────────────────────────────

class PemrosesPerintah:
    """Memproses perintah suara dan menentukan intent"""
    
    # Kata kunci untuk setiap intent
    # Bobot: kata kunci lebih spesifik diberi nilai lebih tinggi
    INTENT_KEYWORDS = {
        "info_kereta": ["kereta", "krl", "kai", "commuter", "stasiun", "argo parahyangan"],
        "info_bus": ["bus", "damri", "primajasa", "elf", "terminal bus"],
        "info_angkot": ["angkot", "angkutan kota", "kode angkot"],
        "info_tmb": ["tmb", "trans metro bandung", "bus rapid", "brt", "koridor"],
        "info_mrt": ["mrt", "mass rapid", "transit jakarta"],
        "jadwal": ["jadwal", "kapan berangkat", "jam keberangkatan", "pukul berapa"],
        "harga": ["harga", "tarif", "biaya", "berapa ongkos", "bayar"],
        "cari_rute": ["rute", "bagaimana cara", "pergi ke", "menuju", "naik apa", "cara dari"],
        "tips": ["tips", "saran", "rekomendasi", "informasi umum"],
        "bantuan": ["bantuan", "help", "bingung", "tidak tahu", "apa saja", "panduan", "tolong"],
        "keluar": ["selesai", "keluar", "berhenti", "sampai jumpa", "terima kasih",
                   "makasih", "exit", "quit"]
    }
    
    # Bobot tambahan untuk kata kunci sangat spesifik
    BOBOT_KHUSUS = {
        "info_kereta": {"kereta": 3, "krl": 3, "kai": 3, "commuter": 3},
        "info_bus": {"bus": 3, "damri": 3, "primajasa": 3},
        "info_angkot": {"angkot": 3},
        "info_tmb": {"tmb": 3, "trans metro": 3, "koridor": 2},
        "bantuan": {"tolong": 2, "bantuan": 3, "help": 3, "panduan": 2},
        "jadwal": {"jadwal": 3, "jam": 2},
        "harga": {"harga": 3, "tarif": 3, "berapa": 2},
    }
    
    @classmethod
    def deteksi_intent(cls, teks):
        """Deteksi intent dari teks input dengan sistem scoring berbobot"""
        if not teks:
            return "tidak_dikenal", {}
        
        teks = teks.lower()
        skor_intent = {}
        
        for intent, keywords in cls.INTENT_KEYWORDS.items():
            skor = 0
            bobot_khusus = cls.BOBOT_KHUSUS.get(intent, {})
            for kw in keywords:
                if kw in teks:
                    skor += bobot_khusus.get(kw, 1)
            if skor > 0:
                skor_intent[intent] = skor
        
        if not skor_intent:
            return "tidak_dikenal", {}
        
        # Ambil intent dengan skor tertinggi
        intent_terbaik = max(skor_intent, key=skor_intent.get)
        
        # Ekstrak entitas (kota, jenis transport)
        entitas = cls._ekstrak_entitas(teks)
        
        return intent_terbaik, entitas
    
    @classmethod
    def _ekstrak_entitas(cls, teks):
        """Ekstrak entitas dari teks"""
        entitas = {}
        
        # Kota
        kota_list = ["bandung", "jakarta", "bogor", "surabaya", "yogyakarta", 
                     "semarang", "tasikmalaya", "banjar"]
        for kota in kota_list:
            if kota in teks:
                if "entitas_kota" not in entitas:
                    entitas["kota"] = []
                entitas["kota"] = entitas.get("kota", [])
                entitas["kota"].append(kota)
        
        # Transport
        transport_map = {
            "kereta": ["kereta", "krl", "commuter"],
            "bus": ["bus", "damri"],
            "angkot": ["angkot", "angkutan kota"],
            "tmb": ["tmb", "trans metro"],
            "mrt": ["mrt"]
        }
        for transport, keywords in transport_map.items():
            if any(kw in teks for kw in keywords):
                entitas["transport"] = transport
                break
        
        return entitas


# ─────────────────────────────────────────────
#  CORE: APLIKASI INFORUTE
# ─────────────────────────────────────────────

class InfoRute:
    """
    Aplikasi Navigasi Transportasi Umum Berbasis Suara
    Mengintegrasikan STT dan TTS untuk interaksi dua arah
    """
    
    VERSI = "1.0.0"
    
    def __init__(self, mode_demo=False):
        self.mode_demo = mode_demo
        self.log_percakapan = []
        self.sesi_aktif = True
        self.jumlah_query = 0
        self.waktu_mulai = datetime.now()
        
        print("=" * 60)
        print("  InfoRute - Panduan Navigasi Transportasi Umum")
        print(f"  Versi {self.VERSI} | Sistem Suara Dua Arah")
        print("=" * 60)
        
        # Inisialisasi modul TTS dan STT
        self.tts = TextToSpeech(bahasa="id")
        self.stt = SpeechToText(bahasa="id-ID")
        self.prosesor = PemrosesPerintah()
        
        # Kalibrasi mikrofon (jika tersedia)
        self.mikrofon_aktif = self.stt.kalibrasi()
    
    def log(self, peran, teks):
        """Catat percakapan ke log"""
        self.log_percakapan.append({
            "waktu": datetime.now().strftime("%H:%M:%S"),
            "peran": peran,
            "teks": teks
        })
    
    def sambutan(self):
        """Tampilkan sambutan awal"""
        pesan = (
            "Selamat datang di InfoRute, panduan navigasi transportasi umum berbasis suara. "
            "Saya siap membantu Anda menemukan informasi rute, jadwal, dan tarif "
            "transportasi umum. Silakan ucapkan pertanyaan Anda."
        )
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def tampilkan_bantuan(self):
        """Tampilkan menu bantuan"""
        pesan = (
            "Anda dapat menanyakan hal-hal berikut kepada saya. "
            "Pertama, rute transportasi dari satu kota ke kota lain. "
            "Kedua, jadwal keberangkatan kereta atau bus. "
            "Ketiga, tarif atau harga tiket. "
            "Keempat, informasi angkot atau Trans Metro Bandung. "
            "Kelima, tips perjalanan. "
            "Contoh: Ucapkan, bagaimana cara ke Jakarta dengan kereta?"
        )
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def proses_kereta(self, entitas):
        """Proses informasi kereta api"""
        kota = entitas.get("kota", ["bandung"])[0] if entitas.get("kota") else "bandung"
        
        if kota not in RUTE_DATABASE or "kereta" not in RUTE_DATABASE[kota]:
            respon = f"Maaf, saya belum memiliki informasi kereta dari {kota}."
            self.tts.bicara(respon)
            return
        
        kereta_list = RUTE_DATABASE[kota]["kereta"]
        
        pesan = f"Berikut informasi kereta dari {kota.title()}. "
        for i, k in enumerate(kereta_list, 1):
            pesan += (
                f"Pilihan {i}: {k['nama']}. "
                f"Tujuan {k['tujuan']}. "
                f"Berangkat dari {k['stasiun_berangkat']}. "
                f"Jadwal tersedia pukul {', '.join(k['jadwal'][:3])} dan lainnya. "
                f"Harga tiket {k['harga']}. "
                f"Estimasi perjalanan {k['durasi']}. "
            )
        
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def proses_bus(self, entitas):
        """Proses informasi bus"""
        kota = entitas.get("kota", ["bandung"])[0] if entitas.get("kota") else "bandung"
        
        if kota not in RUTE_DATABASE or "bus" not in RUTE_DATABASE[kota]:
            respon = f"Maaf, saya belum memiliki informasi bus dari {kota}."
            self.tts.bicara(respon)
            return
        
        bus_list = RUTE_DATABASE[kota]["bus"]
        
        pesan = f"Berikut informasi bus dari {kota.title()}. "
        for i, b in enumerate(bus_list, 1):
            pesan += (
                f"Pilihan {i}: {b['nama']}. "
                f"Tujuan {b['tujuan']}. "
                f"Terminal keberangkatan {b['terminal']}. "
                f"Jadwal pukul {', '.join(b['jadwal'][:3])} dan lainnya. "
                f"Tarif {b['harga']}. "
                f"Durasi perjalanan {b['durasi']}. "
            )
        
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def proses_angkot(self, entitas):
        """Proses informasi angkot"""
        pesan = (
            "Berikut beberapa trayek angkot di Bandung. "
            "Angkot 01 trayek Cicaheum - Ledeng, tarif lima ribu rupiah. "
            "Angkot 02 trayek Kalapa - Dago, tarif lima ribu rupiah. "
            "Angkot 10 trayek Riung Bandung - Kebon Kalapa, tarif lima ribu rupiah. "
            "Angkot beroperasi sekitar pukul lima pagi hingga sembilan malam."
        )
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def proses_tmb(self, entitas):
        """Proses informasi Trans Metro Bandung"""
        tmb_list = RUTE_DATABASE["bandung"]["tmb"]
        
        pesan = "Trans Metro Bandung menyediakan layanan Bus Rapid Transit di Bandung. "
        for tmb in tmb_list:
            pesan += (
                f"Koridor {tmb['koridor']}: {tmb['trayek']}. "
                f"Tarif {tmb['tarif']}. "
                f"Headway atau waktu tunggu {tmb['headway']}. "
                f"Halte utama: {', '.join(tmb['halte_utama'])}. "
            )
        
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def proses_jadwal(self, entitas):
        """Proses informasi jadwal"""
        transport = entitas.get("transport", "kereta")
        kota = entitas.get("kota", ["bandung"])[0] if entitas.get("kota") else "bandung"
        
        if kota in RUTE_DATABASE and transport in RUTE_DATABASE[kota]:
            item = RUTE_DATABASE[kota][transport][0]
            if "jadwal" in item:
                jadwal_str = ", ".join(item["jadwal"])
                pesan = (
                    f"Jadwal {item.get('nama', transport)} dari {kota.title()} "
                    f"adalah pukul {jadwal_str}. "
                    f"Disarankan datang minimal 30 menit sebelum keberangkatan."
                )
            elif "jam_operasi" in item:
                pesan = f"Layanan beroperasi {item['jam_operasi']}."
        else:
            pesan = (
                "Jadwal transportasi bervariasi. "
                "Untuk kereta, silakan kunjungi website KAI atau hubungi 121. "
                "Untuk bus, hubungi Damri di 021-5506685."
            )
        
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def proses_harga(self, entitas):
        """Proses informasi harga/tarif"""
        transport = entitas.get("transport", None)
        
        pesan = "Berikut informasi tarif transportasi umum. "
        
        if transport == "kereta" or not transport:
            pesan += "Kereta Argo Parahyangan Bandung-Jakarta berkisar 110 ribu hingga 250 ribu rupiah. "
        if transport == "bus" or not transport:
            pesan += "Bus Damri Bandung-Jakarta berkisar 70 ribu hingga 120 ribu rupiah. "
        if transport == "tmb" or not transport:
            pesan += "Trans Metro Bandung hanya 4 ribu rupiah sekali jalan. "
        if transport == "angkot" or not transport:
            pesan += "Angkot di Bandung bertarif 5 ribu rupiah. "
        
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def proses_tips(self):
        """Sampaikan tips perjalanan"""
        import random
        tips = random.choice(TIPS_TRANSPORTASI)
        pesan = f"Tips perjalanan untuk Anda: {tips}"
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def tidak_dikenal(self):
        """Tangani input yang tidak dikenali"""
        pesan = (
            "Maaf, saya kurang memahami pertanyaan Anda. "
            "Silakan coba tanyakan tentang rute, jadwal, tarif, atau jenis transportasi. "
            "Ucapkan bantuan untuk mendengar panduan lengkap."
        )
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def tangani_intent(self, intent, entitas, teks_asli):
        """Arahkan ke handler yang sesuai berdasarkan intent"""
        self.jumlah_query += 1
        
        handler_map = {
            "info_kereta": lambda: self.proses_kereta(entitas),
            "info_bus": lambda: self.proses_bus(entitas),
            "info_angkot": lambda: self.proses_angkot(entitas),
            "info_tmb": lambda: self.proses_tmb(entitas),
            "info_mrt": lambda: self.tts.bicara(
                "MRT Jakarta melayani rute Lebak Bulus hingga Bundaran HI. "
                "Tarif mulai dari 3 ribu hingga 14 ribu rupiah. "
                "Beroperasi pukul 05.00 hingga 24.00."
            ),
            "jadwal": lambda: self.proses_jadwal(entitas),
            "harga": lambda: self.proses_harga(entitas),
            "cari_rute": lambda: self._cari_rute(entitas, teks_asli),
            "tips": lambda: self.proses_tips(),
            "bantuan": lambda: self.tampilkan_bantuan(),
            "tidak_dikenal": lambda: self.tidak_dikenal(),
        }
        
        aksi = handler_map.get(intent, handler_map["tidak_dikenal"])
        aksi()
    
    def _cari_rute(self, entitas, teks_asli):
        """Cari rute berdasarkan entitas"""
        kota_list = entitas.get("kota", [])
        transport = entitas.get("transport", None)
        
        if not kota_list:
            pesan = (
                "Untuk mencari rute, sebutkan kota asal dan tujuan Anda. "
                "Contoh: Bagaimana cara dari Bandung ke Jakarta dengan kereta?"
            )
            self.tts.bicara(pesan)
            return
        
        kota_asal = kota_list[0] if kota_list else "bandung"
        kota_tujuan = kota_list[1] if len(kota_list) > 1 else "jakarta"
        
        pesan = f"Mencari rute dari {kota_asal.title()} ke {kota_tujuan.title()}. "
        
        if transport == "kereta" or not transport:
            pesan += (
                "Dengan kereta, Anda bisa menggunakan KA Argo Parahyangan. "
                "Berangkat dari Stasiun Bandung, tiba di Stasiun Gambir Jakarta. "
                "Durasi sekitar 3 setengah jam. "
            )
        
        if transport == "bus" or not transport:
            pesan += (
                "Dengan bus, tersedia layanan Damri dari Terminal Leuwipanjang. "
                "Durasi perjalanan 3 hingga 5 jam tergantung kondisi lalu lintas. "
            )
        
        self.tts.bicara(pesan)
        self.log("sistem", pesan)
    
    def input_pengguna(self):
        """Terima input dari pengguna (suara atau keyboard)"""
        if self.mikrofon_aktif and not self.mode_demo:
            self.tts.bicara("Silakan ucapkan pertanyaan Anda.", cetak=False)
            teks = self.stt.dengarkan("Mendengarkan")
        else:
            print("\n💬 Masukkan perintah Anda:")
            try:
                teks = input(">>> ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                teks = "selesai"
        
        if teks:
            self.log("pengguna", teks)
        return teks
    
    def jalankan(self):
        """Loop utama aplikasi InfoRute"""
        try:
            self.sambutan()
            self.tampilkan_bantuan()
            
            print("\n" + "─" * 60)
            print("📱 Mode:", "Suara" if self.mikrofon_aktif else "Keyboard (Demo)")
            print("─" * 60)
            
            while self.sesi_aktif:
                try:
                    teks = self.input_pengguna()
                    
                    if not teks:
                        self.tts.bicara("Saya tidak mendengar apapun. Silakan coba lagi.")
                        continue
                    
                    # Deteksi intent
                    intent, entitas = self.prosesor.deteksi_intent(teks)
                    
                    # Tangani keluar
                    if intent == "keluar":
                        durasi = (datetime.now() - self.waktu_mulai).seconds // 60
                        penutup = (
                            f"Terima kasih telah menggunakan InfoRute. "
                            f"Sesi berlangsung {durasi} menit dengan {self.jumlah_query} pertanyaan. "
                            "Selamat bepergian dan semoga perjalanan Anda menyenangkan!"
                        )
                        self.tts.bicara(penutup)
                        self.sesi_aktif = False
                        break
                    
                    # Proses intent
                    self.tangani_intent(intent, entitas, teks)
                    
                    # Tanya apakah ada yang ingin ditanyakan lagi
                    time.sleep(0.5)
                    self.tts.bicara(
                        "Apakah ada informasi lain yang ingin Anda ketahui?",
                        cetak=False
                    )
                    print("\n💡 (Ucapkan 'selesai' untuk mengakhiri sesi)")
                    
                except KeyboardInterrupt:
                    print("\n\n[Interupsi pengguna]")
                    self.tts.bicara("Sesi dihentikan. Terima kasih telah menggunakan InfoRute.")
                    break
        
        finally:
            self.tts.bersihkan()
            self._tampilkan_statistik()
    
    def _tampilkan_statistik(self):
        """Tampilkan statistik sesi"""
        durasi = (datetime.now() - self.waktu_mulai).seconds
        print("\n" + "=" * 60)
        print("  STATISTIK SESI")
        print("=" * 60)
        print(f"  Durasi       : {durasi // 60} menit {durasi % 60} detik")
        print(f"  Total Query  : {self.jumlah_query}")
        print(f"  Log Sesi     : {len(self.log_percakapan)} entri")
        print("=" * 60)
        
        # Simpan log ke file
        self._simpan_log()
    
    def _simpan_log(self):
        """Simpan log percakapan ke file JSON"""
        log_path = "/home/claude/inforute/sesi_log.json"
        with open(log_path, "w", encoding="utf-8") as f:
            json.dump({
                "sesi": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "jumlah_query": self.jumlah_query,
                "percakapan": self.log_percakapan
            }, f, ensure_ascii=False, indent=2)
        print(f"  Log tersimpan: {log_path}")


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

def main():
    """Titik masuk utama aplikasi"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="InfoRute - Navigasi Transportasi Umum Berbasis Suara"
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Jalankan dalam mode demo (input keyboard)"
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"InfoRute {InfoRute.VERSI}"
    )
    
    args = parser.parse_args()
    
    # Jalankan aplikasi
    app = InfoRute(mode_demo=args.demo)
    app.jalankan()


if __name__ == "__main__":
    main()
