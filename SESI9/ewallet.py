# Parent Exception
class PaymentError(Exception):
    pass

# Custom Exception
class InsufficientBalanceError(PaymentError):
    pass

class InvalidPinError(PaymentError):
    pass

class InvalidAmountError(PaymentError):
    pass

class AccountBlockedError(PaymentError):
    pass

# Class OOP
class EWallet:
    def __init__(self, saldo, pin, status=True):
        self.saldo = saldo
        self.pin = pin
        self.status = status

    def bayar(self, nominal, input_pin):

        # Error akun diblokir
        if not self.status:
            raise AccountBlockedError(
                "Akun diblokir, transaksi ditolak!"
            )

        # Error PIN salah
        if input_pin != self.pin:
            raise InvalidPinError(
                "PIN yang dimasukkan salah!"
            )

        # Error nominal tidak valid
        if nominal <= 0:
            raise InvalidAmountError(
                "Nominal harus lebih dari 0!"
            )

        # Error saldo kurang
        if nominal > self.saldo:
            raise InsufficientBalanceError(
                "Saldo tidak mencukupi!"
            )

        self.saldo -= nominal
        return f"Pembayaran berhasil. Sisa saldo: Rp{self.saldo}"

# Program utama
dompet = EWallet(
    saldo=100000,
    pin="1234",
    status=True
)

try:
    nominal = int(input("Masukkan nominal pembayaran: Rp"))
    pin = input("Masukkan PIN: ")

    hasil = dompet.bayar(nominal, pin)

except InvalidPinError as e:
    print("Error:", e)

except InvalidAmountError as e:
    print("Error:", e)

except InsufficientBalanceError as e:
    print("Error:", e)

except AccountBlockedError as e:
    print("Error:", e)

except ValueError:
    print("Error: Input harus angka!")

else:
    print(hasil)

finally:
    print("Program selesai dijalankan.")