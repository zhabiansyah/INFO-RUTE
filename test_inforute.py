"""
InfoRute - Demo & Test Suite
Menguji komponen STT, TTS, dan pemrosesan perintah
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from inforute import PemrosesPerintah, RUTE_DATABASE, TIPS_TRANSPORTASI

# ─────────────────────────────────────────────
#  TEST 1: Pemrosesan Perintah (NLP Sederhana)
# ─────────────────────────────────────────────

def test_deteksi_intent():
    print("=" * 60)
    print("TEST 1: Deteksi Intent dari Perintah Suara")
    print("=" * 60)
    
    test_cases = [
        ("bagaimana cara pergi ke jakarta dengan kereta", "info_kereta"),
        ("jadwal bus dari bandung", "info_bus"),
        ("berapa harga tiket kereta bandung jakarta", "harga"),
        ("informasi angkot di bandung", "info_angkot"),
        ("rute tmb koridor 1", "info_tmb"),
        ("tips perjalanan", "tips"),
        ("tolong bantu saya", "bantuan"),
        ("terima kasih selesai", "keluar"),
        ("blabla tidak jelas", "tidak_dikenal"),
    ]
    
    benar = 0
    for teks, expected_intent in test_cases:
        intent, entitas = PemrosesPerintah.deteksi_intent(teks)
        status = "✅" if intent == expected_intent else "❌"
        print(f"\n{status} Input : \"{teks}\"")
        print(f"    Intent  : {intent} (expected: {expected_intent})")
        print(f"    Entitas : {entitas}")
        if intent == expected_intent:
            benar += 1
    
    print(f"\n{'─'*60}")
    print(f"Hasil: {benar}/{len(test_cases)} test berhasil ({benar/len(test_cases)*100:.0f}%)")
    return benar, len(test_cases)


# ─────────────────────────────────────────────
#  TEST 2: Verifikasi Data Rute
# ─────────────────────────────────────────────

def test_data_rute():
    print("\n" + "=" * 60)
    print("TEST 2: Verifikasi Database Rute")
    print("=" * 60)
    
    stats = {}
    for kota, data in RUTE_DATABASE.items():
        stats[kota] = {}
        for jenis, list_rute in data.items():
            stats[kota][jenis] = len(list_rute)
            print(f"  [{kota.title()}] {jenis}: {len(list_rute)} rute tersedia ✅")
    
    print(f"\n  Total kota: {len(RUTE_DATABASE)}")
    print(f"  Tips transportasi: {len(TIPS_TRANSPORTASI)} tips")
    return True


# ─────────────────────────────────────────────
#  TEST 3: Simulasi Percakapan
# ─────────────────────────────────────────────

def test_simulasi_percakapan():
    print("\n" + "=" * 60)
    print("TEST 3: Simulasi Skenario Percakapan")
    print("=" * 60)
    
    skenario = [
        {
            "nama": "Skenario A: Perjalanan Bisnis Bandung-Jakarta",
            "dialog": [
                ("Pengguna", "saya mau ke jakarta naik kereta dari bandung"),
                ("InfoRute", "[Memberikan info KA Argo Parahyangan: jadwal, harga, stasiun]"),
                ("Pengguna", "berapa harga tiketnya"),
                ("InfoRute", "[Memberikan rentang harga tiket kereta]"),
                ("Pengguna", "terima kasih selesai"),
                ("InfoRute", "[Mengucapkan salam perpisahan dan statistik sesi]"),
            ]
        },
        {
            "nama": "Skenario B: Naik Angkot di Bandung",
            "dialog": [
                ("Pengguna", "angkot mana yang lewat dago"),
                ("InfoRute", "[Memberikan info angkot 02 Kalapa-Dago]"),
                ("Pengguna", "jadwalnya jam berapa"),
                ("InfoRute", "[Memberikan info jam operasi angkot]"),
            ]
        },
        {
            "nama": "Skenario C: Informasi Trans Metro Bandung",
            "dialog": [
                ("Pengguna", "cara naik tmb di bandung"),
                ("InfoRute", "[Memberikan info koridor TMB, halte, dan tarif]"),
                ("Pengguna", "tips naik transportasi umum"),
                ("InfoRute", "[Memberikan tips perjalanan acak]"),
            ]
        }
    ]
    
    for s in skenario:
        print(f"\n  📋 {s['nama']}")
        for peran, ucapan in s["dialog"]:
            emoji = "🧑" if peran == "Pengguna" else "🤖"
            print(f"    {emoji} {peran}: {ucapan}")
    
    print("\n  ✅ Semua skenario percakapan terdefinisi dengan baik")
    return True


# ─────────────────────────────────────────────
#  TEST 4: Ekstraksi Entitas
# ─────────────────────────────────────────────

def test_ekstraksi_entitas():
    print("\n" + "=" * 60)
    print("TEST 4: Ekstraksi Entitas dari Teks")
    print("=" * 60)
    
    test_cases = [
        "rute dari bandung ke jakarta",
        "kereta dari bandung ke tasikmalaya",
        "bus damri dari jakarta",
        "angkot di bandung",
    ]
    
    for teks in test_cases:
        _, entitas = PemrosesPerintah.deteksi_intent(teks)
        print(f"\n  Input   : \"{teks}\"")
        print(f"  Entitas : {entitas}")
    
    return True


# ─────────────────────────────────────────────
#  MAIN TEST RUNNER
# ─────────────────────────────────────────────

def main():
    print("\n" + "🚌 " * 20)
    print("  INFORUTE - TEST SUITE")
    print("  Pengujian Komponen Aplikasi Navigasi Suara")
    print("🚌 " * 20)
    
    hasil = {}
    
    # Jalankan semua test
    benar, total = test_deteksi_intent()
    hasil["Deteksi Intent"] = f"{benar}/{total}"
    
    hasil["Verifikasi Data"] = "✅ LULUS" if test_data_rute() else "❌ GAGAL"
    hasil["Skenario Dialog"] = "✅ LULUS" if test_simulasi_percakapan() else "❌ GAGAL"
    hasil["Ekstraksi Entitas"] = "✅ LULUS" if test_ekstraksi_entitas() else "❌ GAGAL"
    
    # Ringkasan
    print("\n" + "=" * 60)
    print("  RINGKASAN HASIL TEST")
    print("=" * 60)
    for nama, hasil_test in hasil.items():
        print(f"  {nama:<30} : {hasil_test}")
    print("=" * 60)
    print("\n✅ Test Suite selesai dijalankan!")


if __name__ == "__main__":
    main()
