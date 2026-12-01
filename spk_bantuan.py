
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ===============================
# DATABASE
# ===============================

conn = sqlite3.connect("bansos.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS penerima (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT,
    umur INTEGER,
    pekerjaan TEXT,
    pendapatan INTEGER,
    perkawinan TEXT,
    rumah TEXT,
    pendidikan TEXT,
    disabilitas TEXT,
    aset TEXT,
    tanggungan INTEGER
)
""")

conn.commit()

# ===============================
# KONFIGURASI
# ===============================

root = tk.Tk()
root.title("SPK Penerima Bantuan Sosial")
root.geometry("1150x700")
root.configure(bg="#F1F5F9")

# ===============================
# FUNGSI
# ===============================

def ambil_data():
    cursor.execute("SELECT * FROM penerima")
    return cursor.fetchall()


def bersihkan():
    for entry in entries:
        entry.delete(0, tk.END)


def simpan_data():

    try:
        data = (
            nama.get(),
            int(umur.get()),
            pekerjaan.get(),
            int(pendapatan.get()),
            perkawinan.get(),
            rumah.get(),
            pendidikan.get(),
            disabilitas.get(),
            aset.get(),
            int(tanggungan.get())
        )

        if not nama.get().strip():
            messagebox.showwarning(
                "Peringatan", "Nama wajib diisi!"
            )
            return

        cursor.execute("""
        INSERT INTO penerima
        (nama, umur, pekerjaan, pendapatan,
        perkawinan, rumah, pendidikan,
        disabilitas, aset, tanggungan)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)

        conn.commit()

        messagebox.showinfo(
            "Berhasil", "Data berhasil disimpan!"
        )

        bersihkan()
        tampil_data()

    except ValueError:
        messagebox.showerror(
            "Error", "Umur, pendapatan, dan tanggungan harus berupa angka!"
        )


def tampil_data():

    for item in tabel.get_children():
        tabel.delete(item)

    for row in ambil_data():
        tabel.insert("", tk.END, values=row)


def hapus_data():

    selected = tabel.selection()

    if not selected:
        messagebox.showwarning(
            "Peringatan", "Pilih data yang ingin dihapus!"
        )
        return

    konfirmasi = messagebox.askyesno(
        "Konfirmasi", "Hapus data ini?"
    )

    if konfirmasi:
        item = tabel.item(selected[0])
        id_data = item["values"][0]

        cursor.execute(
            "DELETE FROM penerima WHERE id=?",
            (id_data,)
        )

        conn.commit()
        tampil_data()


# ===============================
# NILAI KRITERIA SAW
# ===============================

def hitung_saw(p):

    def umur_nilai(x):
        if x >= 60: return 5
        if x >= 50: return 4
        if x >= 40: return 3
        if x >= 18: return 2
        return 1

    def pekerjaan_nilai(x):
        return {
            "Tidak Bekerja": 5,
            "Buruh Harian": 4,
            "Petani": 4,
            "Pedagang Kecil": 3,
            "Karyawan": 2,
            "PNS": 1
        }.get(x, 1)

    def pendapatan_nilai(x):
        if x < 1000000: return 5
        if x <= 2000000: return 4
        if x <= 3000000: return 3
        if x <= 5000000: return 2
        return 1

    def rumah_nilai(x):
        return {
            "Tidak Layak": 5,
            "Kurang Layak": 4,
            "Sederhana": 3,
            "Layak": 2,
            "Sangat Layak": 1
        }.get(x, 1)

    def disabilitas_nilai(x):
        return 5 if x == "Ya" else 1

    def aset_nilai(x):
        return {
            "Tidak Memiliki": 5,
            "Sedikit": 4,
            "Sedang": 3,
            "Banyak": 2
        }.get(x, 1)

    def tanggungan_nilai(x):
        if x >= 5: return 5
        if x == 4: return 4
        if x == 3: return 3
        if x >= 1: return 2
        return 1

    skor = (
        umur_nilai(p[2]) * 0.10 +
        pekerjaan_nilai(p[3]) * 0.10 +
        pendapatan_nilai(p[4]) * 0.25 +
        rumah_nilai(p[6]) * 0.15 +
        disabilitas_nilai(p[8]) * 0.15 +
        aset_nilai(p[9]) * 0.10 +
        tanggungan_nilai(p[10]) * 0.15
    )

    return round(skor / 5 * 100, 2)


def perangkingan():

    for item in tabel.get_children():
        tabel.delete(item)

    data = ambil_data()

    hasil = []

    for p in data:
        hasil.append((
            p[1],
            hitung_saw(p)
        ))

    hasil.sort(key=lambda x: x[1], reverse=True)

    for i, item in enumerate(hasil, 1):
        tabel.insert(
            "",
            tk.END,
            values=(i, item[0], item[1])
        )


# ===============================
# SIDEBAR
# ===============================

sidebar = tk.Frame(
    root,
    bg="#1E293B",
    width=220
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(
    sidebar,
    text="SPK BANSOS",
    bg="#1E293B",
    fg="white",
    font=("Arial", 20, "bold")
).pack(pady=30)


# ===============================
# KONTEN UTAMA
# ===============================

content = tk.Frame(root, bg="#F1F5F9")
content.pack(side="right", fill="both", expand=True)

judul = tk.Label(
    content,
    text="Dashboard Penerima Bantuan Sosial",
    bg="#F1F5F9",
    fg="#1E293B",
    font=("Arial", 22, "bold")
)

judul.pack(anchor="w", padx=25, pady=25)


# ===============================
# FORM INPUT
# ===============================

form = tk.LabelFrame(
    content,
    text="FORM DATA CALON PENERIMA",
    bg="white",
    padx=15,
    pady=15,
    font=("Arial", 11, "bold")
)

form.pack(fill="x", padx=25, pady=5)

fields = [
    "Nama",
    "Umur",
    "Pekerjaan",
    "Pendapatan",
    "Status Perkawinan",
    "Kondisi Rumah",
    "Pendidikan",
    "Disabilitas",
    "Aset",
    "Jumlah Tanggungan"
]

entries = []

nama = tk.StringVar()
umur = tk.StringVar()
pekerjaan = tk.StringVar()
pendapatan = tk.StringVar()
perkawinan = tk.StringVar()
rumah = tk.StringVar()
pendidikan = tk.StringVar()
disabilitas = tk.StringVar()
aset = tk.StringVar()
tanggungan = tk.StringVar()

variables = [
    nama, umur, pekerjaan, pendapatan,
    perkawinan, rumah, pendidikan,
    disabilitas, aset, tanggungan
]

options = {
    2: [
        "Tidak Bekerja", "Buruh Harian",
        "Petani", "Pedagang Kecil",
        "Karyawan", "PNS"
    ],
    4: [
        "Belum Menikah", "Menikah",
        "Cerai Hidup", "Cerai Mati"
    ],
    5: [
        "Tidak Layak", "Kurang Layak",
        "Sederhana", "Layak", "Sangat Layak"
    ],
    6: [
        "Tidak Sekolah", "SD", "SMP",
        "SMA", "Diploma", "Sarjana"
    ],
    7: ["Ya", "Tidak"],
    8: [
        "Tidak Memiliki", "Sedikit",
        "Sedang", "Banyak"
    ]
}

for i, field in enumerate(fields):

    row = i // 2
    col = (i % 2) * 2

    tk.Label(
        form,
        text=field,
        bg="white"
    ).grid(row=row, column=col, sticky="w", padx=5, pady=7)

    if i in options:
        widget = ttk.Combobox(
            form,
            textvariable=variables[i],
            values=options[i],
            state="readonly",
            width=25
        )
    else:
        widget = ttk.Entry(
            form,
            textvariable=variables[i],
            width=28
        )

    widget.grid(row=row, column=col+1, padx=5, pady=7)
    entries.append(widget)


# ===============================
# TOMBOL
# ===============================

buttons = tk.Frame(content, bg="#F1F5F9")
buttons.pack(anchor="w", padx=25, pady=15)

tk.Button(
    buttons,
    text="SIMPAN DATA",
    bg="#2563EB",
    fg="white",
    width=15,
    command=simpan_data
).pack(side="left", padx=5)

tk.Button(
    buttons,
    text="HAPUS DATA",
    bg="#DC2626",
    fg="white",
    width=15,
    command=hapus_data
).pack(side="left", padx=5)

tk.Button(
    buttons,
    text="HITUNG SAW",
    bg="#059669",
    fg="white",
    width=15,
    command=perangkingan
).pack(side="left", padx=5)

tk.Button(
    buttons,
    text="TAMPIL DATA",
    bg="#475569",
    fg="white",
    width=15,
    command=tampil_data
).pack(side="left", padx=5)


# ===============================
# TABEL DATA
# ===============================

frame_tabel = tk.LabelFrame(
    content,
    text="DATA / HASIL PERANGKINGAN",
    bg="white",
    padx=10,
    pady=10
)

frame_tabel.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=10
)

kolom = (
    "ID", "Nama", "Umur", "Pekerjaan",
    "Pendapatan", "Perkawinan", "Rumah",
    "Pendidikan", "Disabilitas", "Aset",
    "Tanggungan"
)

tabel = ttk.Treeview(
    frame_tabel,
    columns=kolom,
    show="headings"
)

for col in kolom:
    tabel.heading(col, text=col)
    tabel.column(col, width=95, anchor="center")

scroll = ttk.Scrollbar(
    frame_tabel,
    orient="vertical",
    command=tabel.yview
)

tabel.configure(yscrollcommand=scroll.set)

tabel.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")


# ===============================
# TAMPIL DATA AWAL
# ===============================

tampil_data()

root.mainloop()

conn.close()
