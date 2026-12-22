"""Aplikasi Pembayaran (Kasir) - Python Tkinter, tanpa library tambahan."""
import csv
import os
import sys
import tkinter as tk
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from tkinter import messagebox, simpledialog, ttk

FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_CSV = os.path.join(FOLDER, "transaksi.csv")
BANK = ["", "BCA", "BNI", "BRI", "Mandiri", "BSI", "Bank Sumut"]
BG = "#f4f4f4"
NOL = Decimal("0")


def ke_angka(teks):
    """'20.000,50' -> Decimal('20000.50')"""
    bersih = teks.strip().replace(".", "").replace(",", ".")
    try:
        return Decimal(bersih) if bersih else NOL
    except InvalidOperation:
        return NOL


def ke_rupiah(angka):
    """Decimal('20000') -> '20.000,00'"""
    angka = angka.quantize(Decimal("0.01"), ROUND_HALF_UP)
    return f"{angka:,.2f}".replace(",", "#").replace(".", ",").replace("#", ".")


def font(ukuran, tebal=False):
    # ukuran negatif = satuan piksel, agar tata letak tidak berubah
    return ("Segoe UI", -ukuran, "bold" if tebal else "normal")


class Pembayaran(tk.Tk):
    def __init__(self, total=Decimal("17248")):
        super().__init__()
        self.title("Pembayaran")
        self.geometry("880x570")
        self.resizable(False, False)
        self.configure(bg=BG)
        self.total = total
        self.kolom = {}
        self.urutan = []
        self.buat_tampilan()
        self.pasang_tombol()
        self.reset()

    # ---------- tampilan ----------
    def label(self, teks, x, y, tebal=False, ukuran=17):
        tk.Label(self, text=teks, bg=BG, font=font(ukuran, tebal)).place(
            x=x, y=y, anchor="e")

    def input_uang(self, nama, x, y, lebar=176):
        var = tk.StringVar()
        cek = (self.register(self.hanya_angka), "%P")
        e = tk.Entry(self, textvariable=var, justify="right", font=font(17),
                     relief="solid", bd=1, validate="key", validatecommand=cek)
        e.place(x=x, y=y, width=lebar, height=28, anchor="w")
        e.bind("<FocusIn>", lambda _: self.masuk(e, var))
        e.bind("<FocusOut>", lambda _: var.set(ke_rupiah(ke_angka(var.get()))))
        var.trace_add("write", lambda *_: self.hitung())
        self.kolom[nama] = (var, e)
        self.urutan.append(e)

    def tombol_hapus(self, x, y, perintah):
        tk.Button(self, text="⊘", font=font(18, True), relief="groove",
                  takefocus=False, command=perintah).place(
            x=x, y=y, width=32, height=28, anchor="w")

    def buat_tampilan(self):
        self.label("Total :", 145, 108, ukuran=28)
        self.lbl_total = tk.Label(self, bg="white", anchor="e", padx=8,
                                  font=font(64), relief="solid", bd=1)
        self.lbl_total.place(x=155, y=60, width=690, height=92)
        self.lbl_total.bind("<Double-Button-1>", lambda _: self.ubah_total())

        baris = [("tunai", "Tunai :", 185), ("kredit", "Kredit :", 217),
                 ("debit", "Kartu Debit :", 251), ("kartu", "Kartu Kredit :", 285)]
        for nama, teks, y in baris:
            self.label(teks, 145, y)
            self.input_uang(nama, 155, y)

        self.label("Deposit :", 512, 183)
        self.input_uang("deposit", 522, 180)
        self.tombol_hapus(340, 183, lambda: self.hapus("tunai"))
        self.tombol_hapus(706, 180, lambda: self.hapus("deposit"))
        self.tombol_hapus(815, 210, lambda: self.hapus("kredit"))

        self.bank = {}
        for nama, y in (("debit", 251), ("kartu", 285)):
            self.label("Bank :", 399, y)
            cb = ttk.Combobox(self, values=BANK, state="readonly", font=font(15))
            cb.place(x=405, y=y, width=120, height=28, anchor="w")
            ket = tk.Entry(self, font=font(15), relief="solid", bd=1)
            ket.place(x=532, y=y, width=275, height=28, anchor="w")
            self.bank[nama] = (cb, ket)
            self.urutan += [cb, ket]
            self.tombol_hapus(815, y, lambda n=nama: self.hapus(n))

        self.label("Total Bayar :", 145, 353, True)
        self.lbl_bayar = tk.Label(self, bg="#5f5f5f", fg="black", anchor="e",
                                  padx=6, font=font(34, True))
        self.lbl_bayar.place(x=155, y=327, width=440, height=54)
        self.label("Kembali :", 145, 415, True)
        self.lbl_kembali = tk.Label(self, bg="#999999", anchor="e", padx=6,
                                    font=font(34, True))
        self.lbl_kembali.place(x=155, y=389, width=440, height=54)

        for teks, x, lebar, perintah in (
                ("🖨   Simpan + Cetak", 220, 262, lambda: self.simpan(True)),
                ("💾   Simpan", 490, 262, self.simpan),
                ("↻  Batal", 760, 92, self.batal)):
            b = tk.Button(self, text=teks, font=font(17, True),
                          relief="groove", command=perintah)
            b.place(x=x, y=461, width=lebar, height=36)

        for teks, x, lebar in (
                ("[Page-Up / Page-Down] : Berpindah", 20, 245),
                ("[Enter] : Validasi", 273, 122)):
            tk.Label(self, text=teks, bg="#bdbdbd", font=font(14)).place(
                x=x, y=515, width=lebar, height=28)

    # ---------- fungsi ----------
    def hanya_angka(self, teks):
        return all(c in "0123456789.," for c in teks) and \
            teks.count(",") <= 1 and len(teks) <= 18

    def masuk(self, e, var):
        nilai = ke_angka(var.get())
        var.set("" if nilai == 0 else ke_rupiah(nilai).replace(".", "")
                .removesuffix(",00"))
        e.after_idle(lambda: e.select_range(0, "end"))

    def nilai(self, nama):
        return ke_angka(self.kolom[nama][0].get())

    def total_bayar(self):
        return sum((self.nilai(n) for n in self.kolom), NOL)

    def hitung(self):
        if len(self.kolom) < 5:
            return
        bayar = self.total_bayar()
        selisih = bayar - self.total
        self.lbl_total.config(text=ke_rupiah(self.total))
        self.lbl_bayar.config(text=ke_rupiah(bayar))
        # nilai minus artinya uang masih kurang
        self.lbl_kembali.config(text=ke_rupiah(selisih),
                                fg="#8b0000" if selisih < 0 else "black")

    def hapus(self, nama):
        self.kolom[nama][0].set("0,00")
        if nama in self.bank:
            cb, ket = self.bank[nama]
            cb.set("")
            ket.delete(0, "end")

    def reset(self):
        for nama in self.kolom:
            self.hapus(nama)
        self.hitung()
        self.kolom["tunai"][1].focus_set()

    def batal(self):
        if messagebox.askyesno("Batal", "Batalkan pembayaran ini?"):
            self.reset()

    def ubah_total(self):
        teks = simpledialog.askstring(
            "Total belanja", "Masukkan total (contoh: 17248):", parent=self)
        if teks is not None:
            baru = ke_angka(teks)
            if baru > 0:
                self.total = baru
                self.hitung()
            else:
                messagebox.showwarning("Total", "Total harus lebih dari 0.")

    def pesan_salah(self):
        """Mengembalikan pesan kesalahan, atau None jika pembayaran sah."""
        kurang = self.total - self.total_bayar()
        if kurang > 0:
            return f"Pembayaran kurang Rp {ke_rupiah(kurang)}"
        if self.total_bayar() - self.nilai("tunai") > self.total:
            return "Pembayaran non-tunai tidak boleh melebihi total."
        for nama, judul in (("debit", "Kartu Debit"), ("kartu", "Kartu Kredit")):
            if self.nilai(nama) > 0 and not self.bank[nama][0].get():
                return f"Pilih bank untuk {judul}."
        return None

    def validasi(self, _=None):
        fokus = self.focus_get()
        if isinstance(fokus, tk.Button):
            fokus.invoke()
            return
        for var, e in self.kolom.values():
            if e == fokus:
                var.set(ke_rupiah(ke_angka(var.get())))
        salah = self.pesan_salah()
        if salah:
            messagebox.showwarning("Validasi", salah)
        else:
            kembali = self.total_bayar() - self.total
            messagebox.showinfo(
                "Validasi", f"Pembayaran valid.\nKembali: Rp {ke_rupiah(kembali)}")

    def simpan(self, cetak=False):
        salah = self.pesan_salah()
        if salah:
            messagebox.showwarning("Belum bisa disimpan", salah)
            return
        waktu = datetime.now()
        nomor = waktu.strftime("TRX%Y%m%d%H%M%S%f")
        bayar = self.total_bayar()
        data = {"No": nomor, "Waktu": waktu.strftime("%d-%m-%Y %H:%M:%S"),
                "Total": ke_rupiah(self.total)}
        for nama in ("tunai", "kredit", "debit", "kartu", "deposit"):
            data[nama] = ke_rupiah(self.nilai(nama))
        for nama in ("debit", "kartu"):
            cb, ket = self.bank[nama]
            data["bank_" + nama] = cb.get()
            data["ket_" + nama] = ket.get()
        data["Total Bayar"] = ke_rupiah(bayar)
        data["Kembali"] = ke_rupiah(bayar - self.total)
        try:
            baru = not os.path.exists(FILE_CSV)
            with open(FILE_CSV, "a", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=data.keys(), delimiter=";")
                if baru:
                    w.writeheader()
                w.writerow(data)
        except OSError as err:
            messagebox.showerror("Gagal menyimpan",
                                 f"Tutup file transaksi.csv lalu coba lagi.\n{err}")
            return
        if cetak:
            self.cetak_struk(data)
        messagebox.showinfo("Tersimpan", f"Transaksi {nomor} tersimpan.\n"
                                         f"Kembali: Rp {data['Kembali']}")
        self.reset()

    def cetak_struk(self, data):
        garis = "-" * 32
        isi = ["STRUK PEMBAYARAN".center(32), garis, data["No"], data["Waktu"], garis]
        for judul, kunci in (("Total", "Total"), ("Tunai", "tunai"),
                             ("Kredit", "kredit"), ("Kartu Debit", "debit"),
                             ("Kartu Kredit", "kartu"), ("Deposit", "deposit"),
                             ("Total Bayar", "Total Bayar"), ("Kembali", "Kembali")):
            if data[kunci] != "0,00" or kunci == "Kembali":
                isi.append(f"{judul:<14}{data[kunci]:>18}")
        isi += [garis, "Terima kasih".center(32)]
        path = os.path.join(FOLDER, f"struk_{data['No']}.txt")
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(isi) + "\n")
            if sys.platform == "win32":
                os.startfile(path, "print")  # kirim ke printer default
        except OSError as err:
            messagebox.showwarning(
                "Cetak", f"Transaksi tersimpan, tetapi struk gagal dicetak.\n{err}")

    # ---------- keyboard ----------
    def pindah(self, arah):
        fokus = self.focus_get()
        i = self.urutan.index(fokus) if fokus in self.urutan else 0
        self.urutan[(i + arah) % len(self.urutan)].focus_set()
        return "break"

    def pasang_tombol(self):
        # urutan dari atas ke bawah, Deposit setelah Kartu Kredit
        deposit = self.kolom["deposit"][1]
        self.urutan.remove(deposit)
        self.urutan.append(deposit)
        self.bind_all("<Prior>", lambda _: self.pindah(-1))
        self.bind_all("<Next>", lambda _: self.pindah(1))
        self.bind("<Return>", self.validasi)
        self.bind("<KP_Enter>", self.validasi)
        self.bind("<Escape>", lambda _: self.batal())


if __name__ == "__main__":
    Pembayaran().mainloop()
