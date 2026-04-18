# Class Induk
class Pembayaran:
    def proses_pembayaran(self, nominal):
        pass


# Class Turunan (Polymorphism)
class TransferBank(Pembayaran):
    def proses_pembayaran(self, nominal):
        print(f"Pembayaran sebesar Rp{nominal} via Transfer Bank berhasil")


class EWallet(Pembayaran):
    def proses_pembayaran(self, nominal):
        print(f"Pembayaran sebesar Rp{nominal} via E-Wallet berhasil")


class Pulsa(Pembayaran):
    def proses_pembayaran(self, nominal):
        print(f"Pembayaran sebesar Rp{nominal} via Pulsa berhasil")


# Sistem Top Up Game
def top_up_game():
    print("=== SISTEM TOP UP GAME ===")

    # Pilih game
    print("Pilih Game:")
    print("1. Mobile Legends")
    print("2. Free Fire")
    print("3. PUBG")

    game = input("Masukkan pilihan game: ")

    if game == "1":
        nama_game = "Mobile Legends"
    elif game == "2":
        nama_game = "Free Fire"
    elif game == "3":
        nama_game = "PUBG"
    else:
        print("Game tidak valid!")
        return

    # Input ID
    user_id = input("Masukkan ID Player: ")

    # Pilih nominal
    print("Pilih Nominal:")
    print("1. 10000")
    print("2. 50000")
    print("3. 100000")

    nominal_pilihan = input("Masukkan pilihan nominal: ")

    if nominal_pilihan == "1":
        nominal = 10000
    elif nominal_pilihan == "2":
        nominal = 50000
    elif nominal_pilihan == "3":
        nominal = 100000
    else:
        print("Nominal tidak valid!")
        return

    # Pilih metode pembayaran
    print("Pilih Metode Pembayaran:")
    print("1. Transfer Bank")
    print("2. E-Wallet")
    print("3. Pulsa")

    metode = input("Masukkan pilihan metode: ")

    if metode == "1":
        pembayaran = TransferBank()
    elif metode == "2":
        pembayaran = EWallet()
    elif metode == "3":
        pembayaran = Pulsa()
    else:
        print("Metode tidak valid!")
        return

    # Proses pembayaran
    pembayaran.proses_pembayaran(nominal)

    # Output
    print(f"Top up {nama_game} berhasil untuk ID {user_id} 🎮")
    print("Terima kasih telah menggunakan layanan kami 😊")


# Menjalankan program
top_up_game()