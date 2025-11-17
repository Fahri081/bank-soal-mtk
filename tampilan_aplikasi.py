from bank_soal import *
import os

def tampilan_awal():
    # Bersihkan layar sesuai OS
    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 50)
    print("🎓 Selamat Datang di Aplikasi Bank Soal 🎓")
    print("=" * 50)
    print(
        """
    Bab yang tersedia :
    1. Eksponen
    2. Logaritma
    3. Baris Aritmatika
    """
    )
    print("=" * 50)

if __name__ == "__main__":
    tampilan_awal()
    try:
        pilihan_user = int(input("👉 Silahkan masukan pilihanmu disini: "))
        print("=" * 50)

        if pilihan_user == 1:
            bank_soal = soal_eksponen()
            skor = tampilan_soal(bank_soal)
            nilai = skor * 10
            print("=" * 50)
            print("📊 Hasil Akhir")
            print(f"Soal benar : {skor}")
            print(f"Nilai      : {nilai}")
            print("=" * 50)

        elif pilihan_user == 2:
            bank_soal = soal_logaritma()
            skor = tampilan_soal(bank_soal)
            nilai = skor * 10
            print("=" * 50)
            print("📊 Hasil Akhir")
            print(f"Soal benar : {skor}")
            print(f"Nilai      : {nilai}")
            print("=" * 50)
            
        elif pilihan_user == 3:
            bank_soal = soal_baris_aritmetika()
            skor = tampilan_soal(bank_soal)
            nilai = skor * 10
            print("=" * 50)
            print("📊 Hasil Akhir")
            print(f"Soal benar : {skor}")
            print(f"Nilai      : {nilai}")
            print("=" * 50)
            
        else:
            print("❌ Pilihan tidak tersedia, coba lagi.")

    except ValueError:
        print("❌ Input harus berupa angka.")