
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ==========================================
# DATA PRODUK
# ==========================================

produk = [
    {
        "id": 1,
        "nama": "Petualangan Tintin: Di Tanah Sovyet",
        "kategori": "Buku",
        "harga": 81750,
        "stok": 20,
        "deskripsi": "Buku komik petualangan Tintin."
    },
    {
        "id": 2,
        "nama": "Petualangan Tintin: Cerutu Sang Firaun",
        "kategori": "Buku",
        "harga": 74250,
        "stok": 15,
        "deskripsi": "Komik petualangan karya Herge."
    },
    {
        "id": 3,
        "nama": "Buku Belajar Python Pemula",
        "kategori": "Buku",
        "harga": 95000,
        "stok": 25,
        "deskripsi": "Panduan belajar pemrograman Python."
    },
    {
        "id": 4,
        "nama": "Buku Algoritma dan Pemrograman",
        "kategori": "Buku",
        "harga": 85000,
        "stok": 18,
        "deskripsi": "Buku dasar algoritma dan pemrograman."
    },
    {
        "id": 5,
        "nama": "Faber Castell Color Pen",
        "kategori": "Stationery",
        "harga": 8900,
        "stok": 50,
        "deskripsi": "Pulpen warna untuk kebutuhan sekolah."
    },
    {
        "id": 6,
        "nama": "Estudee Origami Paper",
        "kategori": "Stationery",
        "harga": 18800,
        "stok": 30,
        "deskripsi": "Kertas origami untuk kerajinan."
    },
    {
        "id": 7,
        "nama": "Eversac Backpack",
        "kategori": "Bags",
        "harga": 171600,
        "stok": 10,
        "deskripsi": "Tas ransel untuk sekolah dan aktivitas."
    },
    {
        "id": 8,
        "nama": "Kukiko Keychain Plush",
        "kategori": "Toys",
        "harga": 29500,
        "stok": 12,
        "deskripsi": "Gantungan kunci boneka."
    }
]


def rupiah(angka):
    return "Rp " + format(angka, ",").replace(",", ".")


# ==========================================
# APLIKASI UTAMA
# ==========================================

class GramediaApp:

    def __init__(self, root):
        self.root = root
        self.root.title("GRAMEDIA BOOKSTORE")
        self.root.geometry("1200x750")
        self.root.minsize(950, 650)
        self.root.configure(bg="#f5f5f5")

        self.keranjang = {}
        self.kategori = "Semua"
        self.keyword = ""

        self.header()
        self.dashboard()

    # ======================================
    # HEADER
    # ======================================

    def header(self):

        header = tk.Frame(
            self.root,
            bg="#D71920",
            height=85
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="GRAMEDIA",
            bg="#D71920",
            fg="white",
            font=("Arial", 25, "bold")
        ).pack(side="left", padx=25)

        self.search_var = tk.StringVar()

        search = tk.Entry(
            header,
            textvariable=self.search_var,
            font=("Arial", 12),
            width=35
        )
        search.pack(side="left", padx=20, ipady=8)

        search.insert(0, "")

        tk.Button(
            header,
            text="CARI PRODUK",
            bg="#333333",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.cari_produk
        ).pack(side="left")

        tk.Button(
            header,
            text="KERANJANG",
            bg="#D71920",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            command=self.halaman_keranjang
        ).pack(side="right", padx=30)

        # MENU NAVIGASI

        menu = tk.Frame(self.root, bg="white")
        menu.pack(fill="x")

        menu_items = [
            "Beranda",
            "Buku",
            "Stationery",
            "Bags",
            "Toys"
        ]

        for item in menu_items:
            tk.Button(
                menu,
                text=item,
                bg="white",
                fg="#333333",
                font=("Arial", 11),
                relief="flat",
                padx=18,
                pady=12,
                command=lambda x=item: self.pilih_kategori(x)
            ).pack(side="left")

    # ======================================
    # MEMBERSIHKAN HALAMAN
    # ======================================

    def clear_page(self):

        for widget in self.root.winfo_children()[2:]:
            widget.destroy()

    # ======================================
    # DASHBOARD
    # ======================================

    def dashboard(self):

        self.clear_page()

        main = tk.Frame(self.root, bg="#f5f5f5")
        main.pack(fill="both", expand=True)

        # BANNER

        banner = tk.Frame(
            main,
            bg="#9E1118",
            height=145
        )
        banner.pack(fill="x", padx=25, pady=20)
        banner.pack_propagate(False)

        tk.Label(
            banner,
            text="SELAMAT DATANG DI GRAMEDIA",
            bg="#9E1118",
            fg="white",
            font=("Arial", 23, "bold")
        ).pack(pady=(28, 5))

        tk.Label(
            banner,
            text="Temukan buku dan perlengkapan favoritmu!",
            bg="#9E1118",
            fg="white",
            font=("Arial", 12)
        ).pack()

        # KATEGORI

        tk.Label(
            main,
            text="KATEGORI PRODUK",
            bg="#f5f5f5",
            fg="#333333",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", padx=30)

        kategori_frame = tk.Frame(main, bg="#f5f5f5")
        kategori_frame.pack(fill="x", padx=25, pady=10)

        categories = [
            "Semua",
            "Buku",
            "Stationery",
            "Bags",
            "Toys"
        ]

        for kat in categories:

            tk.Button(
                kategori_frame,
                text=kat,
                font=("Arial", 11, "bold"),
                bg="white",
                fg="#D71920",
                relief="solid",
                bd=1,
                width=15,
                pady=10,
                command=lambda x=kat: self.pilih_kategori(x)
            ).pack(side="left", padx=5)

        # JUDUL PRODUK

        tk.Label(
            main,
            text="PRODUK PILIHAN",
            bg="#f5f5f5",
            font=("Arial", 17, "bold")
        ).pack(anchor="w", padx=30, pady=(15, 5))

        # AREA PRODUK SCROLL

        canvas = tk.Canvas(main, bg="#f5f5f5", highlightthickness=0)
        scrollbar = ttk.Scrollbar(
            main,
            orient="vertical",
            command=canvas.yview
        )

        product_area = tk.Frame(canvas, bg="#f5f5f5")

        product_area.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=product_area,
            anchor="nw"
        )

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=20)
        scrollbar.pack(side="right", fill="y")

        # FILTER PRODUK

        daftar = []

        for p in produk:

            cocok_kategori = (
                self.kategori == "Semua"
                or p["kategori"] == self.kategori
            )

            cocok_cari = (
                self.keyword.lower() in p["nama"].lower()
            )

            if cocok_kategori and cocok_cari:
                daftar.append(p)

        # TAMPILKAN KARTU PRODUK

        for i, p in enumerate(daftar):

            card = tk.Frame(
                product_area,
                bg="white",
                width=250,
                height=225,
                relief="solid",
                bd=1
            )

            card.grid(
                row=i // 4,
                column=i % 4,
                padx=8,
                pady=10,
                sticky="nsew"
            )

            card.pack_propagate(False)

            tk.Label(
                card,
                text="📚" if p["kategori"] == "Buku" else "🛍",
                bg="white",
                font=("Arial", 35)
            ).pack(pady=5)

            tk.Label(
                card,
                text=p["nama"],
                bg="white",
                fg="#333333",
                font=("Arial", 10, "bold"),
                wraplength=210,
                height=2
            ).pack(pady=3)

            tk.Label(
                card,
                text=rupiah(p["harga"]),
                bg="white",
                fg="#D71920",
                font=("Arial", 12, "bold")
            ).pack(pady=3)

            tk.Button(
                card,
                text="DETAIL PRODUK",
                bg="#D71920",
                fg="white",
                relief="flat",
                command=lambda x=p: self.detail_produk(x)
            ).pack(pady=5)

    # ======================================
    # PILIH KATEGORI
    # ======================================

    def pilih_kategori(self, kategori):

        self.kategori = (
            "Semua" if kategori == "Beranda" else kategori
        )
        self.keyword = ""
        self.search_var.set("")
        self.dashboard()

    # ======================================
    # PENCARIAN PRODUK
    # ======================================

    def cari_produk(self):

        self.keyword = self.search_var.get().strip()
        self.kategori = "Semua"
        self.dashboard()

    # ======================================
    # DETAIL PRODUK
    # ======================================

    def detail_produk(self, p):

        self.clear_page()

        frame = tk.Frame(self.root, bg="white")
        frame.pack(fill="both", expand=True, padx=30, pady=30)

        tk.Label(
            frame,
            text="DETAIL PRODUK",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#D71920"
        ).pack(pady=20)

        tk.Label(
            frame,
            text="📚",
            font=("Arial", 70),
            bg="white"
        ).pack(pady=10)

        tk.Label(
            frame,
            text=p["nama"],
            font=("Arial", 18, "bold"),
            bg="white"
        ).pack(pady=10)

        tk.Label(
            frame,
            text=rupiah(p["harga"]),
            font=("Arial", 16, "bold"),
            fg="#D71920",
            bg="white"
        ).pack(pady=5)

        tk.Label(
            frame,
            text="Kategori: " + p["kategori"],
            font=("Arial", 12),
            bg="white"
        ).pack(pady=5)

        tk.Label(
            frame,
            text="Stok tersedia: " + str(p["stok"]),
            font=("Arial", 12),
            bg="white"
        ).pack(pady=5)

        tk.Label(
            frame,
            text=p["deskripsi"],
            font=("Arial", 12),
            bg="white"
        ).pack(pady=10)

        tk.Button(
            frame,
            text="TAMBAH KE KERANJANG",
            bg="#D71920",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=12,
            command=lambda: self.tambah_keranjang(p)
        ).pack(pady=15)

        tk.Button(
            frame,
            text="KEMBALI",
            command=self.dashboard
        ).pack()

    # ======================================
    # TAMBAH KERANJANG
    # ======================================

    def tambah_keranjang(self, p):

        jumlah = self.keranjang.get(p["id"], 0)

        if jumlah >= p["stok"]:
            messagebox.showwarning(
                "Stok habis",
                "Jumlah pembelian sudah mencapai stok."
            )
            return

        self.keranjang[p["id"]] = jumlah + 1

        messagebox.showinfo(
            "Berhasil",
            p["nama"] + " berhasil ditambahkan ke keranjang!"
        )

    # ======================================
    # HALAMAN KERANJANG
    # ======================================

    def halaman_keranjang(self):

        self.clear_page()

        frame = tk.Frame(self.root, bg="white")
        frame.pack(fill="both", expand=True, padx=25, pady=25)

        tk.Label(
            frame,
            text="KERANJANG BELANJA",
            font=("Arial", 20, "bold"),
            fg="#D71920",
            bg="white"
        ).pack(pady=15)

        tabel = ttk.Treeview(
            frame,
            columns=("nama", "harga", "jumlah", "subtotal"),
            show="headings",
            height=12
        )

        tabel.heading("nama", text="Nama Produk")
        tabel.heading("harga", text="Harga")
        tabel.heading("jumlah", text="Jumlah")
        tabel.heading("subtotal", text="Subtotal")

        tabel.column("nama", width=350)
        tabel.column("harga", width=150)
        tabel.column("jumlah", width=100)
        tabel.column("subtotal", width=180)

        tabel.pack(fill="x", pady=10)

        total = 0

        for p in produk:

            jumlah = self.keranjang.get(p["id"], 0)

            if jumlah > 0:

                subtotal = p["harga"] * jumlah
                total += subtotal

                tabel.insert(
                    "",
                    "end",
                    iid=str(p["id"]),
                    values=(
                        p["nama"],
                        rupiah(p["harga"]),
                        jumlah,
                        rupiah(subtotal)
                    )
                )

        tk.Label(
            frame,
            text="TOTAL PEMBAYARAN: " + rupiah(total),
            font=("Arial", 16, "bold"),
            fg="#D71920",
            bg="white"
        ).pack(pady=15)

        tombol = tk.Frame(frame, bg="white")
        tombol.pack(pady=10)

        tk.Button(
            tombol,
            text="HAPUS PRODUK",
            bg="#555555",
            fg="white",
            padx=15,
            pady=10,
            command=lambda: self.hapus_keranjang(tabel)
        ).pack(side="left", padx=10)

        tk.Button(
            tombol,
            text="CHECKOUT",
            bg="#D71920",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=25,
            pady=10,
            command=self.checkout
        ).pack(side="left", padx=10)

        tk.Button(
            tombol,
            text="LANJUT BELANJA",
            padx=15,
            pady=10,
            command=self.dashboard
        ).pack(side="left", padx=10)

    # ======================================
    # HAPUS KERANJANG
    # ======================================

    def hapus_keranjang(self, tabel):

        pilihan = tabel.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih produk yang ingin dihapus."
            )
            return

        for item in pilihan:
            self.keranjang.pop(int(item), None)

        messagebox.showinfo(
            "Berhasil",
            "Produk berhasil dihapus."
        )

        self.halaman_keranjang()

    # ======================================
    # CHECKOUT
    # ======================================

    def checkout(self):

        if not self.keranjang:
            messagebox.showwarning(
                "Keranjang kosong",
                "Silakan pilih produk terlebih dahulu."
            )
            return

        self.clear_page()

        frame = tk.Frame(self.root, bg="white")
        frame.pack(fill="both", expand=True, padx=40, pady=25)

        tk.Label(
            frame,
            text="CHECKOUT PESANAN",
            font=("Arial", 20, "bold"),
            fg="#D71920",
            bg="white"
        ).pack(pady=15)

        # FORM PEMBELI

        tk.Label(
            frame,
            text="Nama Pembeli",
            bg="white"
        ).pack(anchor="w", pady=5)

        nama = tk.Entry(frame, font=("Arial", 12))
        nama.pack(fill="x", ipady=6)

        tk.Label(
            frame,
            text="Nomor Telepon",
            bg="white"
        ).pack(anchor="w", pady=5)

        telepon = tk.Entry(frame, font=("Arial", 12))
        telepon.pack(fill="x", ipady=6)

        tk.Label(
            frame,
            text="Alamat Pengiriman",
            bg="white"
        ).pack(anchor="w", pady=5)

        alamat = tk.Text(frame, height=3, font=("Arial", 11))
        alamat.pack(fill="x")

        tk.Label(
            frame,
            text="Metode Pembayaran",
            bg="white"
        ).pack(anchor="w", pady=8)

        pembayaran = ttk.Combobox(
            frame,
            values=[
                "Transfer Bank",
                "COD",
                "E-Wallet"
            ],
            state="readonly"
        )
        pembayaran.current(0)
        pembayaran.pack(fill="x", ipady=5)

        total = sum(
            p["harga"] * self.keranjang.get(p["id"], 0)
            for p in produk
        )

        tk.Label(
            frame,
            text="Total: " + rupiah(total),
            fg="#D71920",
            bg="white",
            font=("Arial", 16, "bold")
        ).pack(pady=15)

        def proses_pesanan():

            if not nama.get().strip():
                messagebox.showwarning(
                    "Peringatan",
                    "Nama pembeli harus diisi."
                )
                return

            if not telepon.get().strip():
                messagebox.showwarning(
                    "Peringatan",
                    "Nomor telepon harus diisi."
                )
                return

            if not alamat.get("1.0", "end").strip():
                messagebox.showwarning(
                    "Peringatan",
                    "Alamat pengiriman harus diisi."
                )
                return

            if not pembayaran.get():
                messagebox.showwarning(
                    "Peringatan",
                    "Pilih metode pembayaran."
                )
                return

            data_pesanan = {
                "nama": nama.get(),
                "telepon": telepon.get(),
                "alamat": alamat.get("1.0", "end").strip(),
                "pembayaran": pembayaran.get(),
                "total": total,
                "waktu": datetime.now().strftime("%d-%m-%Y %H:%M")
            }

            self.keranjang.clear()

            self.halaman_sukses(data_pesanan)

        tk.Button(
            frame,
            text="BUAT PESANAN",
            bg="#D71920",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=25,
            pady=12,
            command=proses_pesanan
        ).pack(pady=10)

        tk.Button(
            frame,
            text="KEMBALI",
            command=self.halaman_keranjang
        ).pack()

    # ======================================
    # PESANAN BERHASIL
    # ======================================

    def halaman_sukses(self, data):

        self.clear_page()

        frame = tk.Frame(self.root, bg="white")
        frame.pack(fill="both", expand=True, padx=40, pady=40)

        tk.Label(
            frame,
            text="✓",
            font=("Arial", 60, "bold"),
            fg="green",
            bg="white"
        ).pack(pady=10)

        tk.Label(
            frame,
            text="PESANAN BERHASIL DIBUAT!",
            font=("Arial", 21, "bold"),
            fg="#D71920",
            bg="white"
        ).pack(pady=10)

        informasi = (
            "Nama Pembeli : " + data["nama"] + "\n\n"
            "Nomor Telepon : " + data["telepon"] + "\n\n"
            "Alamat : " + data["alamat"] + "\n\n"
            "Pembayaran : " + data["pembayaran"] + "\n\n"
            "Total Pembayaran : " + rupiah(data["total"]) + "\n\n"
            "Tanggal : " + data["waktu"]
        )

        tk.Label(
            frame,
            text=informasi,
            font=("Arial", 12),
            justify="left",
            bg="white"
        ).pack(pady=15)

        tk.Button(
            frame,
            text="KEMBALI KE BERANDA",
            bg="#D71920",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=12,
            command=self.dashboard
        ).pack(pady=20)


# ==========================================
# MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    app = GramediaApp(root)

    root.mainloop()

