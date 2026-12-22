
import tkinter as tk
from tkinter import ttk, messagebox


class AplikasiPembayaran:
    def __init__(self, root):
        self.root = root
        self.root.title("Pembayaran")
        self.root.geometry("720x540")
        self.root.resizable(False, False)
        self.root.configure(bg="#eeeeee")

        # Total transaksi
        self.total_transaksi = 17248.00

        # Variabel pembayaran
        self.tunai = tk.StringVar(value="20000")
        self.kredit = tk.StringVar(value="0")
        self.debit = tk.StringVar(value="0")
        self.kartu_kredit = tk.StringVar(value="0")
        self.deposit = tk.StringVar(value="0")

        self.bank_debit = tk.StringVar(value="Pilih Bank")
        self.bank_kredit = tk.StringVar(value="Pilih Bank")

        self.total_bayar = tk.StringVar()
        self.kembalian = tk.StringVar()

        self.buat_tampilan()
        self.hitung_pembayaran()

    def format_rupiah(self, angka):
        return f"{angka:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    def ambil_angka(self, nilai):
        try:
            return float(nilai.replace(".", "").replace(",", "."))
        except ValueError:
            return 0.0

    def buat_tampilan(self):

        # Judul aplikasi
        judul = tk.Label(
            self.root,
            text="PEMBAYARAN",
            font=("Arial", 17, "bold"),
            bg="#eeeeee",
            fg="#222222"
        )
        judul.pack(pady=15)

        # Frame utama
        utama = tk.Frame(
            self.root,
            bg="white",
            bd=1,
            relief="solid"
        )
        utama.pack(padx=25, pady=5, fill="both", expand=True)

        # Bagian total
        tk.Label(
            utama,
            text="Total :",
            font=("Arial", 15, "bold"),
            bg="white"
        ).place(x=30, y=25)

        tk.Label(
            utama,
            text=self.format_rupiah(self.total_transaksi),
            font=("Arial", 32, "bold"),
            bg="#f5f5f5",
            fg="black",
            anchor="e",
            width=18
        ).place(x=190, y=15)

        # Garis pemisah
        tk.Label(
            utama,
            text="Pembayaran",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#666666"
        ).place(x=30, y=85)

        tk.Frame(
            utama,
            bg="#cccccc",
            height=1,
            width=620
        ).place(x=30, y=108)

        # Fungsi membuat baris pembayaran
        self.buat_baris(utama, "Tunai :", self.tunai, 125)

        self.buat_baris(utama, "Kredit :", self.kredit, 170)

        self.buat_baris(
            utama, "Kartu Debit :", self.debit, 215,
            bank=True, bank_var=self.bank_debit
        )

        self.buat_baris(
            utama, "Kartu Kredit :", self.kartu_kredit, 260,
            bank=True, bank_var=self.bank_kredit
        )

        self.buat_baris(utama, "Deposit :", self.deposit, 305)

        # Total bayar
        tk.Label(
            utama,
            text="Total Bayar :",
            font=("Arial", 13, "bold"),
            bg="white"
        ).place(x=30, y=365)

        tk.Label(
            utama,
            textvariable=self.total_bayar,
            font=("Arial", 21, "bold"),
            bg="#555555",
            fg="white",
            width=16,
            anchor="e"
        ).place(x=230, y=355)

        # Kembalian
        tk.Label(
            utama,
            text="Kembali :",
            font=("Arial", 13, "bold"),
            bg="white"
        ).place(x=30, y=420)

        tk.Label(
            utama,
            textvariable=self.kembalian,
            font=("Arial", 21, "bold"),
            bg="#555555",
            fg="white",
            width=16,
            anchor="e"
        ).place(x=230, y=410)

        # Tombol
        tk.Button(
            utama,
            text="Simpan + Cetak",
            font=("Arial", 10, "bold"),
            bg="#dddddd",
            width=17,
            command=self.simpan_cetak
        ).place(x=100, y=475)

        tk.Button(
            utama,
            text="Simpan",
            font=("Arial", 10, "bold"),
            bg="#dddddd",
            width=14,
            command=self.simpan
        ).place(x=315, y=475)

        tk.Button(
            utama,
            text="Batal",
            font=("Arial", 10, "bold"),
            bg="#dddddd",
            width=12,
            command=self.batal
        ).place(x=495, y=475)

    def buat_baris(self, parent, label, variabel, posisi,
                   bank=False, bank_var=None):

        tk.Label(
            parent,
            text=label,
            font=("Arial", 11),
            bg="white",
            width=15,
            anchor="w"
        ).place(x=30, y=posisi)

        entry = tk.Entry(
            parent,
            textvariable=variabel,
            font=("Arial", 11),
            justify="right",
            width=18
        )
        entry.place(x=190, y=posisi)

        # Menghitung ulang ketika nilai berubah
        variabel.trace_add(
            "write",
            lambda *args: self.hitung_pembayaran()
        )

        if bank:
            pilihan_bank = ttk.Combobox(
                parent,
                textvariable=bank_var,
                values=[
                    "Pilih Bank",
                    "BCA",
                    "BRI",
                    "BNI",
                    "Mandiri",
                    "BSI",
                    "CIMB Niaga"
                ],
                state="readonly",
                width=17
            )
            pilihan_bank.place(x=365, y=posisi)

    def hitung_pembayaran(self):

        tunai = self.ambil_angka(self.tunai.get())
        kredit = self.ambil_angka(self.kredit.get())
        debit = self.ambil_angka(self.debit.get())
        kartu = self.ambil_angka(self.kartu_kredit.get())
        deposit = self.ambil_angka(self.deposit.get())

        jumlah = tunai + kredit + debit + kartu + deposit

        kembali = jumlah - self.total_transaksi

        self.total_bayar.set(self.format_rupiah(jumlah))
        self.kembalian.set(self.format_rupiah(kembali))

    def validasi(self):

        jumlah = (
            self.ambil_angka(self.tunai.get())
            + self.ambil_angka(self.kredit.get())
            + self.ambil_angka(self.debit.get())
            + self.ambil_angka(self.kartu_kredit.get())
            + self.ambil_angka(self.deposit.get())
        )

        if jumlah < self.total_transaksi:
            messagebox.showwarning(
                "Peringatan",
                "Jumlah pembayaran masih kurang!"
            )
            return False

        if self.ambil_angka(self.debit.get()) > 0:
            if self.bank_debit.get() == "Pilih Bank":
                messagebox.showwarning(
                    "Peringatan",
                    "Silakan pilih bank kartu debit!"
                )
                return False

        if self.ambil_angka(self.kartu_kredit.get()) > 0:
            if self.bank_kredit.get() == "Pilih Bank":
                messagebox.showwarning(
                    "Peringatan",
                    "Silakan pilih bank kartu kredit!"
                )
                return False

        return True

    def simpan(self):

        if self.validasi():
            messagebox.showinfo(
                "Berhasil",
                "Data pembayaran berhasil disimpan!"
            )

    def simpan_cetak(self):

        if self.validasi():
            messagebox.showinfo(
                "Simpan dan Cetak",
                "Pembayaran berhasil disimpan dan siap dicetak!"
            )

    def batal(self):

        self.tunai.set("0")
        self.kredit.set("0")
        self.debit.set("0")
        self.kartu_kredit.set("0")
        self.deposit.set("0")

        self.bank_debit.set("Pilih Bank")
        self.bank_kredit.set("Pilih Bank")

        self.hitung_pembayaran()


# Menjalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    aplikasi = AplikasiPembayaran(root)
    root.mainloop()
