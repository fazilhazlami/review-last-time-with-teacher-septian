print("""Angin laut menyapu wajahku saat aku terbangun di sebuah pantai asing di Sumatera Barat, dengan suara
ombak yang terasa begitu nyata seolah bukan mimpi. Di kejauhan, kulihat seorang anak laki-laki membantu
ibunya di depan gubuk sederhana, dan ketika wanita itu memanggil namanya—“Malin”—jantungku
langsung berdegup kencang karena aku sadar aku telah terlempar ke dalam kisah Malin Kundang. Jika
semua ini benar, maka anak itu akan tumbuh menjadi sosok yang durhaka dan berakhir sebagai batu, namun
kali ini aku tidak akan membiarkannya terjadi; apa pun yang harus kulakukan, aku akan mengubah takdir
Malin menjadi anak yang berbakti kepada ibunya.
""")

print("""Aku menarik napas dalam-dalam, mencoba menenangkan pikiranku yang masih kacau...
Malin menatapku, seakan menunggu aku mengatakan sesuatu.
""")

print("""
A. Mendekat dan menyapa
B. Mengamati dari jauh
""")

pilihan1 = input("Takdir mana yang engkau pilih? ").lower()

if pilihan1 == "a":
    print("""Aku mendekat dan mulai berbicara dengan Malin. Hubungan kami mulai hangat.""")

    print("""
    A. Jadi teman Malin
    B. Memberi nasihat
    """)
    pilihan2 = input("Pilihanmu: ").lower()

    if pilihan2 == "a":
        print("""Aku menjadi teman dekat Malin. Ia bermimpi merantau demi ibunya.""")

        print("""
        A. Dukung + ingatkan ibu
        B. Fokuskan pada bakti
        """)
        pilihan3 = input("Pilihanmu: ").lower()

        if pilihan3 == "a":
            print("""Malin ingin merantau, tapi masih peduli pada ibunya.""")

            print("""
            A. Izinkan merantau
            B. Larang pergi
            """)
            pilihan4 = input("Pilihanmu: ").lower()

            if pilihan4 == "a":
                print("""
🌟 ENDING BAIK:
Malin sukses dan tetap berbakti. Ia kembali dan memeluk ibunya.
Takdir berubah.
""")

            elif pilihan4 == "b":
                print("""
🕊️ ENDING DAMAI:
Malin tidak merantau. Hidup sederhana tapi bahagia bersama ibunya.
""")

        elif pilihan3 == "b":
            print("""Malin sangat berbakti dan ragu meninggalkan ibunya.""")

            print("""
            A. Yakinkan tetap bisa sukses
            B. Biarkan tetap tinggal
            """)
            pilihan4 = input("Pilihanmu: ").lower()

            if pilihan4 == "a":
                print("""
🌟 ENDING BAIK:
Malin merantau tapi tetap ingat ibunya.
""")
            else:
                print("""
🕊️ ENDING DAMAI:
Malin memilih tinggal selamanya.
""")

    elif pilihan2 == "b":
        print("""Aku sering memberi nasihat. Malin mulai berpikir dalam.""")

        print("""
        A. Lanjutkan nasihat
        B. Bongkar masa depan
        """)
        pilihan3 = input("Pilihanmu: ").lower()

        if pilihan3 == "a":
            print("""Malin bingung dengan takdirnya.""")

            print("""
            A. Yakinkan bisa berubah
            B. Biarkan saja
            """)
            pilihan4 = input("Pilihanmu: ").lower()

            if pilihan4 == "a":
                print("""
🌟 ENDING BAIK:
Malin memilih jalan benar dan berubah.
""")
            else:
                print("""
💔 ENDING BURUK:
Malin bingung dan akhirnya tetap durhaka.
Menjadi batu.
""")

        elif pilihan3 == "b":
            print("""Malin tumbuh dan kembali sebagai orang kaya.""")

            print("""
            A. Hentikan Malin
            B. Diam saja
            """)
            pilihan4 = input("Pilihanmu: ").lower()

            if pilihan4 == "a":
                print("""
🌟 ENDING BAIK:
Malin sadar dan meminta maaf.
""")
            else:
                print("""
💔 ENDING ASLI:
Malin dikutuk jadi batu.
""")

elif pilihan1 == "b":
    print("""Aku mengamati dari jauh sampai ketahuan.""")

    print("""
    A. Pura-pura tersesat
    B. Pergi diam-diam
    """)
    pilihan2 = input("Pilihanmu: ").lower()

    if pilihan2 == "a":
        print("""Aku mulai dari hubungan netral.""")

        print("""
        A. Membantu mereka
        B. Tetap jaga jarak
        """)
        pilihan3 = input("Pilihanmu: ").lower()

        if pilihan3 == "a":
            print("""Hubungan membaik, Malin ingin merantau.""")

            print("""
            A. Dukung
            B. Larang
            """)
            pilihan4 = input("Pilihanmu: ").lower()

            if pilihan4 == "a":
                print("""
🌟 ENDING BAIK:
Malin sukses tanpa durhaka.
""")
            else:
                print("""
🕊️ ENDING DAMAI:
Malin tetap di kampung.
""")

        else:
            print("""
💔 ENDING BURUK:
Kamu terlalu pasif. Takdir tidak berubah.
Malin menjadi batu.
""")

    elif pilihan2 == "b":
        print("""Kamu terlalu lama diam... semuanya terjadi.""")

        print("""
        A. Coba hentikan
        B. Diam
        """)
        pilihan3 = input("Pilihanmu: ").lower()

        if pilihan3 == "a":
            print("""
🌟 ENDING BERUBAH:
Di detik terakhir Malin sadar.
""")
        else:
            print("""
💔 ENDING ASLI:
Kutukan tetap terjadi.
""")

else:
    print("Pilihan tidak valid.")