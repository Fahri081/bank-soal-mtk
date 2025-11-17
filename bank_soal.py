import random

def soal_eksponen():
   bank_soal = [
    # Level Mudah
    {
        "level": "mudah",
        "pertanyaan": "Berapa hasil dari 7^1",
        "pilihan": ["1", "7", "14", "21"],
        "jawaban": "7",
        "clue": "Bilangan berpangkat 1 akan tetap bernilai bilangan itu sendiri."
    },
    {
        "level": "mudah",
        "pertanyaan": "Berapa hasil dari 9^1",
        "pilihan": ["1", "3", "6", "9"],
        "jawaban": "9",
        "clue": "Ingat bahwa setiap bilangan yang dipangkatkan 1 nilainya tetap sama."
    },
    {
        "level": "mudah",
        "pertanyaan": "Berapa hasil dari 6^1",
        "pilihan": ["3", "6", "9", "12"],
        "jawaban": "6",
        "clue": "Pangkat 1 tidak mengubah nilai bilangan tersebut."
    },
    {
        "level": "mudah",
        "pertanyaan": "Berapa hasil dari 8^2",
        "pilihan": ["16", "32", "64", "128"],
        "jawaban": "64",
        "clue": "Kalikan angka 8 dengan dirinya sendiri dua kali."
    },
    {
        "level": "mudah",
        "pertanyaan": "Berapa hasil dari 2^4",
        "pilihan": ["8", "12", "16", "32"],
        "jawaban": "16",
        "clue": "Kalikan angka 2 sebanyak 4 kali berturut-turut."
    },
    # Level Sedang
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari 3^(2+1)",
        "pilihan": ["27", "9", "6", "12"],
        "jawaban": "27",
        "clue": "Selesaikan dulu operasi dalam tanda kurung, lalu hitung perpangkatannya."
        },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari (2^3)^2",
        "pilihan": ["64", "512", "256", "128"],
        "jawaban": "64",
        "clue": "Gunakan aturan pangkat bertingkat: (a^m)^n = a^(m×n)."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari 5^(3-1)",
        "pilihan": ["5", "10", "25", "125"],
        "jawaban": "25",
        "clue": "Kurangi dulu pangkatnya, lalu hitung hasil perpangkatannya."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari 4^(3-1)",
        "pilihan": ["8", "12", "16", "32"],
        "jawaban": "16",
        "clue": "Kurangi pangkatnya dulu, lalu kalikan angka 4 sesuai hasilnya."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari 2^(5-3)",
        "pilihan": ["2", "4", "6", "8"],
        "jawaban": "4",
        "clue": "Kurangi dulu pangkatnya, lalu kalikan angka 2 sebanyak hasilnya."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari 7^(2-1)",
        "pilihan": ["7", "14", "21", "49"],
        "jawaban": "7",
        "clue": "Kurangi pangkatnya dulu, lalu kalikan angka 7 sesuai hasilnya."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari (3^2)*(3^1)",
        "pilihan": ["6", "9", "18", "27"],
        "jawaban": "27",
        "clue": "Gunakan aturan: a^m × a^n = a^(m+n)."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari 6^(1+2)",
        "pilihan": ["36", "54", "72", "216"],
        "jawaban": "216",
        "clue": "Jumlahkan pangkatnya dulu, lalu kalikan angka 6 sebanyak hasilnya."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari (2^4)/(2^2)",
        "pilihan": ["2", "4", "8", "16"],
        "jawaban": "4",
        "clue": "Gunakan aturan: a^m ÷ a^n = a^(m−n)."
    },
    {
        "level": "sedang",
        "pertanyaan": "Berapa hasil dari (5^2)*(5^3)",
        "pilihan": ["25", "125", "625", "3125"],
        "jawaban": "3125",
        "clue": "Gunakan aturan: a^m × a^n = a^(m+n)."
    },
    
    # Level Sulit
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari (2^3)^3",
        "pilihan": ["64", "128", "512", "1024"],
        "jawaban": "512",
        "clue": "Gunakan aturan pangkat bertingkat: (a^m)^n = a^(m×n)."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari 5^(2*x) jika x=3",
        "pilihan": ["125", "625", "15625", "156"],
        "jawaban": "15625",
        "clue": "Ganti x dengan 3, lalu kalikan pangkatnya dan hitung hasilnya."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari (7^4)/(7^2)",
        "pilihan": ["14", "24", "49", "343"],
        "jawaban": "49",
        "clue": "Gunakan aturan pembagian pangkat: a^m ÷ a^n = a^(m−n)."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari 2^(2*x) jika x=4",
        "pilihan": ["64", "128", "256", "512"],
        "jawaban": "256",
        "clue": "Kalikan 2 dengan x, lalu hitung 2 dipangkatkan hasilnya."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari 3^(x+2) jika x=2",
        "pilihan": ["81", "243", "729", "2187"],
        "jawaban": "81",
        "clue": "Jumlahkan x dengan 2, lalu hitung 3 dipangkatkan hasilnya."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari 4^(x-1) jika x=5",
        "pilihan": ["64", "128", "256", "512"],
        "jawaban": "256",
        "clue": "Kurangi x dengan 1, lalu hitung 4 dipangkatkan hasilnya."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari (6^(2*x))/(6^x) jika x=3",
        "pilihan": ["36", "216", "1296", "7776"],
        "jawaban": "216",
        "clue": "Gunakan aturan: a^(2x) ÷ a^x = a^x."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari 9^(x-2) jika x=4",
        "pilihan": ["9", "27", "81", "243"],
        "jawaban": "81",
        "clue": "Kurangi x dengan 2, lalu hitung 9 dipangkatkan hasilnya."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari 10^(2*x+1) jika x=0",
        "pilihan": ["1", "10", "100", "1000"],
        "jawaban": "10",
        "clue": "Ganti x dengan 0, hitung pangkatnya, lalu cari hasil 10 dipangkatkan itu."
    },
    {
        "level": "sulit",
        "pertanyaan": "Berapa hasil dari 8^(x/3) jika x=6",
        "pilihan": ["8", "16", "32", "64"],
        "jawaban": "64",
        "clue": "Bagi x dengan 3, lalu hitung 8 dipangkatkan hasilnya."
    }
    ]
   return bank_soal
def soal_logaritma():
    bank_soal = [
        # Level Mudah
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₁₀(100)",
        "pilihan": ["1", "2", "10", "100"],
        "jawaban": "2",
        "clue": "Berapa pangkat dari 10 yang menghasilkan 100? Ingat bahwa 10^2 = 100."
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₂(8)",
        "pilihan": ["2", "3", "4", "8"],
        "jawaban": "3",
        "clue": "Berapa kali kamu harus mengalikan 2 agar hasilnya 8?"
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₁₀(1000)",
        "pilihan": ["2", "3", "10", "100"],
        "jawaban": "3",
        "clue": "Berapa pangkat dari 10 yang menghasilkan 1000?"
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₂(16)",
        "pilihan": ["2", "3", "4", "5"],
        "jawaban": "4",
        "clue": "Kalikan 2 berulang kali hingga hasilnya 16. Hitung berapa kali perkalian dilakukan."
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₅(25)",
        "pilihan": ["2", "3", "4", "5"],
        "jawaban": "2",
        "clue": "Berapa pangkat dari 5 yang menghasilkan 25?"
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₃(9)",
        "pilihan": ["1", "2", "3", "9"],
        "jawaban": "2",
        "clue": "Berapa kali kamu harus mengalikan 3 agar hasilnya 9?"
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₁₀(1)",
        "pilihan": ["0", "1", "10", "100"],
        "jawaban": "0",
        "clue": "Setiap bilangan berpangkat 0 hasilnya adalah 1."
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₂(2)",
        "pilihan": ["0", "1", "2", "3"],
        "jawaban": "1",
        "clue": "Berapa pangkat dari 2 yang menghasilkan 2?"
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₄(16)",
        "pilihan": ["2", "3", "4", "5"],
        "jawaban": "2",
        "clue": "Kalikan 4 dengan dirinya sendiri hingga hasilnya 16."
    },
    {
        "level": "mudah",
        "pertanyaan": "Hitung log₇(49)",
        "pilihan": ["1", "2", "3", "7"],
        "jawaban": "2",
        "clue": "Berapa kali kamu harus mengalikan 7 agar hasilnya 49?"
    },

        # Level Sedang
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₂(32)",
        "pilihan": ["4", "5", "6", "8"],
        "jawaban": "5",
        "clue": "Kalikan 2 berulang kali sampai hasilnya 32. Hitung berapa kali perkalian dilakukan."
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₃(81)",
        "pilihan": ["2", "3", "4", "5"],
        "jawaban": "4",
        "clue": "Berapa pangkat dari 3 yang menghasilkan 81?"
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₅(125)",
        "pilihan": ["2", "3", "4", "5"],
        "jawaban": "3",
        "clue": "Kalikan 5 berulang kali hingga hasilnya 125."
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₁₀(0.1)",
        "pilihan": ["-1", "0", "1", "10"],
        "jawaban": "-1",
        "clue": "Ingat bahwa 10^-1 = 0.1. Logaritma bisa menghasilkan bilangan negatif jika hasilnya pecahan."
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₂(1/8)",
        "pilihan": ["-3", "-2", "-1", "0"],
        "jawaban": "-3",
        "clue": "Berapa pangkat negatif dari 2 yang menghasilkan 1/8?"
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₄(64)",
        "pilihan": ["2", "3", "4", "5"],
        "jawaban": "3",
        "clue": "Kalikan 4 berulang kali hingga hasilnya 64."
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₉(81)",
        "pilihan": ["1", "2", "3", "4"],
        "jawaban": "2",
        "clue": "Berapa pangkat dari 9 yang menghasilkan 81?"
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₂(0.25)",
        "pilihan": ["-2", "-1", "0", "1"],
        "jawaban": "-2",
        "clue": "Berapa pangkat negatif dari 2 yang menghasilkan 0.25?"
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₁₀(√1000)",
        "pilihan": ["1.5", "2", "2.5", "3"],
        "jawaban": "1.5",
        "clue": "Cari akar dari 1000 terlebih dahulu, lalu hitung logaritma dari hasilnya."
    },
    {
        "level": "sedang",
        "pertanyaan": "Hitung log₃(1/9)",
        "pilihan": ["-2", "-1", "0", "1"],
        "jawaban": "-2",
        "clue": "Berapa pangkat negatif dari 3 yang menghasilkan 1/9?"
    },
        # Level Sulit
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₂(128)",
        "pilihan": ["6", "7", "8", "9"],
        "jawaban": "7",
        "clue": "Kalikan 2 berulang kali hingga hasilnya 128. Hitung berapa kali dilakukan."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₅(1/125)",
        "pilihan": ["-3", "-2", "-1", "0"],
        "jawaban": "-3",
        "clue": "125 adalah 5^3, maka 1/125 adalah 5^-3."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₄(1/64)",
        "pilihan": ["-2", "-3", "-4", "-5"],
        "jawaban": "-3",
        "clue": "64 adalah 4^3, maka 1/64 adalah 4^-3."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₃(243)",
        "pilihan": ["4", "5", "6", "7"],
        "jawaban": "5",
        "clue": "Kalikan 3 berulang kali hingga hasilnya 243."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₂(1024)",
        "pilihan": ["8", "9", "10", "11"],
        "jawaban": "10",
        "clue": "Berapa kali kamu harus mengalikan 2 agar hasilnya 1024?"
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₇(343)",
        "pilihan": ["2", "3", "4", "5"],
        "jawaban": "3",
        "clue": "Kalikan 7 berulang kali hingga hasilnya 343."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₁₀(0.001)",
        "pilihan": ["-3", "-2", "-1", "0"],
        "jawaban": "-3",
        "clue": "10^-3 = 0.001, jadi logaritma dari 0.001 adalah -3."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₂(512)",
        "pilihan": ["8", "9", "10", "11"],
        "jawaban": "9",
        "clue": "Kalikan 2 berulang kali hingga hasilnya 512."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₃(1/27)",
        "pilihan": ["-3", "-2", "-1", "0"],
        "jawaban": "-3",
        "clue": "27 adalah 3^3, maka 1/27 adalah 3^-3."
    },
    {
        "level": "sulit",
        "pertanyaan": "Hitung log₄(256)",
        "pilihan": ["3", "4", "5", "6"],
        "jawaban": "4",
        "clue": "Kalikan 4 berulang kali hingga hasilnya 256."
    }
    ]
    return bank_soal
def soal_baris_aritmetika():
    bank_soal = [
        # Level Mudah
        {
            "level": "mudah",
            "pertanyaan": "Tentukan beda (d) dari barisan 5, 8, 11, 14,...",
            "pilihan": ["2", "3", "4", "5"],
            "jawaban": "3",
            "clue": "Kurangkan suku kedua dengan suku pertama untuk mendapatkan beda."
        },
        {
            "level": "mudah",
            "pertanyaan": "Suku pertama barisan aritmetika dengan suku ke-5 = 20 dan beda = 4 adalah",
            "pilihan": ["4", "6", "8", "10"],
            "jawaban": "4",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu substitusi nilai n dan d untuk mencari a."
        },
        {
            "level": "mudah",
            "pertanyaan": "Jika suku ke-7 barisan aritmetika adalah 22 dan beda = 3, maka suku pertama adalah",
            "pilihan": ["1", "2", "3", "4"],
            "jawaban": "4",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk a."
        },
        {
            "level": "mudah",
            "pertanyaan": "Barisan 2, 5, 8, 11,... memiliki beda berapa?",
            "pilihan": ["2", "3", "4", "5"],
            "jawaban": "3",
            "clue": "Kurangkan suku kedua dengan suku pertama untuk mendapatkan beda."
        },
        {
            "level": "mudah",
            "pertanyaan": "Suku ke-10 dari barisan aritmetika 1, 4, 7,... adalah",
            "pilihan": ["28", "29", "30", "31"],
            "jawaban": "28",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan a = 1 dan d = 3."
        },
        {
            "level": "mudah",
            "pertanyaan": "Tentukan suku ke-6 dari barisan aritmetika 4,7,10,...",
            "pilihan": ["18", "19", "20", "21"],
            "jawaban": "19",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan a = 4 dan d = 3."
        },
        {
            "level": "mudah",
            "pertanyaan": "Beda dari barisan aritmetika 12,15,18,... adalah",
            "pilihan": ["2", "3", "4", "5"],
            "jawaban": "3",
            "clue": "Kurangkan suku kedua dengan suku pertama."
        },
        {
            "level": "mudah",
            "pertanyaan": "Suku pertama barisan aritmetika 9,12,15,... adalah",
            "pilihan": ["6", "7", "8", "9"],
            "jawaban": "9",
            "clue": "Suku pertama adalah angka pertama dalam barisan."
        },
        {
            "level": "mudah",
            "pertanyaan": "Suku ke-8 dari barisan aritmetika 1,5,9,... adalah",
            "pilihan": ["25", "29", "33", "37"],
            "jawaban": "29",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan a = 1 dan d = 4."
        },
        {
            "level": "mudah",
            "pertanyaan": "Jika suku pertama = 2 dan beda = 4, maka suku ke-5 adalah",
            "pilihan": ["18", "20", "22", "24"],
            "jawaban": "18",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan a = 2 dan d = 4."
        },
        # Level Sedang
        {
            "level": "sedang",
            "pertanyaan": "Jika suku ke-15 barisan aritmetika adalah 50 dan beda = 3, maka suku pertama adalah",
            "pilihan": ["5", "6", "7", "8"],
            "jawaban": "5",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu substitusi nilai Un, n, dan d untuk mencari a."
        },
        {
            "level": "sedang",
            "pertanyaan": "Suku ke-20 dari barisan aritmetika dengan a=2 dan d=5 adalah",
            "pilihan": ["92", "95", "97", "100"],
            "jawaban": "97",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan n = 20."
        },
        {
            "level": "sedang",
            "pertanyaan": "Jika suku pertama = 7 dan suku ke-10 = 34, maka beda barisan adalah",
            "pilihan": ["2", "3", "4", "5"],
            "jawaban": "3",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk d."
        },
        {
            "level": "sedang",
            "pertanyaan": "Dalam barisan aritmetika, suku ke-n = 50. Jika a=5 dan d=3, maka n = ...",
            "pilihan": ["14", "15", "16", "17"],
            "jawaban": "16",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk n."
        },
        {
            "level": "sedang",
            "pertanyaan": "Jumlah 12 kursi diatur dalam barisan aritmetika. Kursi pertama 2, kursi terakhir 24. Berapa beda barisan?",
            "pilihan": ["2", "3", "4", "5"],
            "jawaban": "2",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan n = 12, lalu selesaikan untuk d."
        },
        {
            "level": "sedang",
            "pertanyaan": "Suku ke-15 dari barisan aritmetika 10,15,20,... adalah",
            "pilihan": ["75", "80", "85", "90"],
            "jawaban": "80",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan a = 10 dan d = 5."
        },
        {
            "level": "sedang",
            "pertanyaan": "Jika suku ke-12 = 50 dan beda = 4, maka suku pertama adalah",
            "pilihan": ["2", "3", "4", "5"],
            "jawaban": "2",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk a."
        },
        {
            "level": "sedang",
            "pertanyaan": "Suku ke-n = 100. Jika a=5 dan d=5, maka n = ...",
            "pilihan": ["18", "19", "20", "21"],
            "jawaban": "20",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk n."
        },
        {
            "level": "sedang",
            "pertanyaan": "Jika suku pertama = 7 dan suku ke-20 = 66, maka beda adalah",
            "pilihan": ["2", "3", "4", "5"],
            "jawaban": "3",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk d."
        },
        {
            "level": "sedang",
            "pertanyaan": "Jumlah 10 suku pertama barisan aritmetika 2,6,10,... adalah",
            "pilihan": ["180", "190", "200", "210"],
            "jawaban": "200",
            "clue": "Gunakan rumus Sn = n/2 × (2a + (n−1)d) dengan n = 10, a = 2, dan d = 4."
        },
        # Level Sulit
        {
            "level": "sulit",
            "pertanyaan": "Suku ke-30 dari barisan aritmetika dengan a=10 dan d=7 adalah",
            "pilihan": ["210", "217", "220", "225"],
            "jawaban": "217",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan n = 30."
        },
        {
            "level": "sulit",
            "pertanyaan": "Jika suku ke-25 = 100 dan suku ke-5 = 20, maka beda barisan adalah",
            "pilihan": ["3", "4", "5", "6"],
            "jawaban": "4",
            "clue": "Gunakan selisih antar suku dan jumlah langkahnya: (U25 − U5)/(25 − 5)."
        },
        {
            "level": "sulit",
            "pertanyaan": "Suku ke-n barisan aritmetika adalah 85. Jika a=5 dan d=4, maka n = ...",
            "pilihan": ["20", "21", "22", "23"],
            "jawaban": "21",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk n."
        },
        {
            "level": "sulit",
            "pertanyaan": "Jumlah 50 suku pertama barisan aritmetika dengan a=2 dan d=3 adalah",
            "pilihan": ["3650", "3700", "3750", "3800"],
            "jawaban": "3750",
            "clue": "Gunakan rumus Sn = n/2 × (2a + (n−1)d) dengan n = 50."
        },
        {
            "level": "sulit",
            "pertanyaan": "Dalam barisan aritmetika, suku ke-40 = 200 dan suku ke-10 = 80. Maka beda barisan adalah",
            "pilihan": ["3", "4", "5", "6"],
            "jawaban": "4",
            "clue": "Gunakan selisih antar suku dan jumlah langkahnya: (U40 − U10)/(40 − 10)."
        },
        {
            "level": "sulit",
            "pertanyaan": "Suku ke-50 dari barisan aritmetika dengan a=2 dan d=6 adalah",
            "pilihan": ["296", "298", "300", "302"],
            "jawaban": "296",
            "clue": "Gunakan rumus Un = a + (n−1)d dengan n = 50."
        },
        {
            "level": "sulit",
            "pertanyaan": "Jika suku ke-30 = 155 dan suku ke-10 = 75, maka beda adalah",
            "pilihan": ["3", "4", "5", "6"],
            "jawaban": "4",
            "clue": "Gunakan selisih antar suku dan jumlah langkahnya: (U30 − U10)/(30 − 10)."
        },
        {
            "level": "sulit",
            "pertanyaan": "Suku ke-n = 500. Jika a=10 dan d=5, maka n = ...",
            "pilihan": ["98", "99", "100", "101"],
            "jawaban": "100",
            "clue": "Gunakan rumus Un = a + (n−1)d, lalu selesaikan untuk n."
        },
        {
            "level": "sulit",
            "pertanyaan": "Jumlah 40 suku pertama barisan aritmetika dengan a=3 dan d=7 adalah",
            "pilihan": ["5600", "5620", "5640", "5660"],
            "jawaban": "5600",
            "clue": "Gunakan rumus Sn = n/2 × (2a + (n−1)d) dengan n = 40."
        },
        {
            "level": "sulit",
            "pertanyaan": "Jika suku ke-60 = 302 dan suku ke-20 = 142, maka beda adalah",
            "pilihan": ["3", "4", "5", "6"],
            "jawaban": "4",
            "clue": "Gunakan selisih antar suku dan jumlah langkahnya: (U60 − U20)/(60 − 20)."
        }

    ]
    return bank_soal

    
def tampilan_soal(bank_soal):
    benar = 0
    level = input("Masukan level yang kamu mau (mudah / sedang / sulit): ").lower()
    soal_level = [soal for soal in bank_soal if soal["level"] == level]
    # random.shuffle(soal_level)

    for i, soal in enumerate(soal_level, start=1):
        print("="*40)
        print(f"{i}. {soal['pertanyaan']}")
        huruf_opsi = ["a", "b", "c", "d"]
        for idx, pilihan in enumerate(soal["pilihan"]):
            print(f"{huruf_opsi[idx]}. {pilihan}")

        while True:
            jawaban_user = input("Masukan jawaban (a/b/c/d) atau p untuk menampilkan petunjuk mengerjakan soal : ").strip().lower()
            if jawaban_user == "p":
                print(f"Clue : {bank_soal[i]["clue"]}")
            elif jawaban_user in huruf_opsi:
                break
            else:
                print("Pilihan tidak valid, coba lagi.")

        idx_jawaban = huruf_opsi.index(jawaban_user)
        if soal["pilihan"][idx_jawaban] == soal["jawaban"]:
            benar += 1
            print("✅ Kamu benar\n")
        
        else:
            print(f"❌ Jawabanmu salah, yang benar adalah: {soal['jawaban']}\n")

    return benar
