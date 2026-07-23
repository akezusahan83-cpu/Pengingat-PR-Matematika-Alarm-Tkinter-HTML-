import datetime
import time
import threading
import tkinter as tk
from tkinter import messagebox
from tkhtmlview import HTMLLabel

# List untuk menyimpan semua PR
daftar_pr = []

# Fungsi untuk memperbarui tampilan daftar PR berbasis HTML
def perbarui_tampilan_html():
    if not daftar_pr:
        isi_html = "<p style='color: #757575;'>Belum ada PR yang ditambahkan.</p>"
    else:
        isi_html = "<ol style='font-family: Arial; font-size: 13px; color: #333; padding-left: 20px;'>"
        for pr in daftar_pr:
            status = "<span style='color: #4CAF50; font-weight: bold;'>[Aktif]</span>" if pr["aktif"] else "<span style='color: #9E9E9E;'>[Selesai]</span>"
            waktu_str = pr["target_waktu"].strftime("%d/%m/%Y %H:%M WIB")
            isi_html += f"<li><b>{pr['tugas']}</b> — Tenggat: <b style='color: #2196F3;'>{waktu_str}</b> {status}</li>"
        isi_html += "</ol>"

    html_label.set_html(f"""
    <div style='font-family: Arial; padding: 8px;'>
        <h3 style='color: #2196F3; margin-bottom: 5px;'>📋 Daftar Pekerjaan Rumah</h3>
        {isi_html}
        <hr style='border: none; border-top: 1px dashed #E0E0E0; margin-top: 15px;'>
        <p style='text-align: right; color: #B0BEC5; font-size: 10px; font-style: italic; margin: 0;'>
            🔒 PR Alarm App • Target Date Enabled
        </p>
    </div>
    """)

# Fungsi latar belakang untuk mengecek waktu target PR
def cek_semua_alarm():
    while True:
        sekarang = datetime.datetime.now()
        for pr in daftar_pr:
            # Jika PR masih aktif dan waktu sekarang sudah melewati/sama dengan target waktu
            if pr["aktif"] and sekarang >= pr["target_waktu"]:
                pr["aktif"] = False  # Tandai selesai
                root.bell()
                messagebox.showinfo(
                    "🚨 TENGGAT PR TIBA!", 
                    f"Waktunya mengumpulkan / menyelesaikan PR:\n\n📌 {pr['tugas']}\nTenggat: {pr['target_waktu'].strftime('%d/%m/%Y %H:%M WIB')}"
                )
                perbarui_tampilan_html()
        time.sleep(3)

# Fungsi untuk menambahkan PR baru dengan Tanggal + Jam
def tambah_pr():
    if len(daftar_pr) >= 10:
        messagebox.showwarning("Kapasitas Penuh", "Daftar PR sudah penuh (Maksimal 10 PR)!")
        return

    tugas = entry_tugas.get().strip()
    
    try:
        tgl = int(entry_tgl.get())
        bln = int(entry_bln.get())
        thn = int(entry_thn.get())
        jam = int(entry_jam.get())
        menit = int(entry_menit.get())
        
        # Buat objek datetime target
        target_waktu = datetime.datetime(thn, bln, tgl, jam, menit)
        
    except ValueError:
        messagebox.showerror("Error Input", "Tanggal, Bulan, Tahun, Jam, dan Menit harus berupa angka yang valid!")
        return

    if not tugas:
        messagebox.showwarning("Peringatan", "Nama tugas/PR tidak boleh kosong!")
        return

    sekarang = datetime.datetime.now()
    if target_waktu < sekarang:
        messagebox.showwarning("Tanggal Lewat", "Waktu yang kamu masukkan sudah lewat dari waktu sekarang!")
        return

    # Simpan ke daftar PR
    daftar_pr.append({
        "tugas": tugas,
        "target_waktu": target_waktu,
        "aktif": True
    })

    # Perbarui GUI dan beri konfirmasi
    perbarui_tampilan_html()
    label_status.config(
        text=f"✅ PR diset untuk {target_waktu.strftime('%d/%m/%Y %H:%M WIB')}", 
        fg="green"
    )

# --- MEMBUAT JENDELA UTAMA GUI ---
root = tk.Tk()
root.title("Pengingat PR & Alarm Tenggat Waktu")
root.geometry("500x560")
root.resizable(False, False)

# Waktu saat ini untuk mengisi nilai default di form
sekarang = datetime.datetime.now()

# 1. Frame Form Input
frame_input = tk.LabelFrame(root, text=" Form Tenggat PR ", font=("Arial", 10, "bold"), padx=10, pady=10)
frame_input.pack(fill="x", padx=15, pady=10)

# Input Nama Tugas
tk.Label(frame_input, text="Nama PR / Tugas:").grid(row=0, column=0, columnspan=2, sticky="w", pady=4)
entry_tugas = tk.Entry(frame_input, width=38)
entry_tugas.grid(row=0, column=2, columnspan=4, sticky="w", pady=4)

# Input Tanggal / Bulan / Tahun
tk.Label(frame_input, text="Tgl (1-31):").grid(row=1, column=0, sticky="w", pady=4)
entry_tgl = tk.Entry(frame_input, width=5)
entry_tgl.grid(row=1, column=1, sticky="w", pady=4)
entry_tgl.insert(0, str(sekarang.day))

tk.Label(frame_input, text="Bln (1-12):").grid(row=1, column=2, sticky="w", pady=4)
entry_bln = tk.Entry(frame_input, width=5)
entry_bln.grid(row=1, column=3, sticky="w", pady=4)
entry_bln.insert(0, str(sekarang.month))

tk.Label(frame_input, text="Thn:").grid(row=1, column=4, sticky="w", pady=4)
entry_thn = tk.Entry(frame_input, width=7)
entry_thn.grid(row=1, column=5, sticky="w", pady=4)
entry_thn.insert(0, str(sekarang.year))

# Input Jam / Menit
tk.Label(frame_input, text="Jam (0-23):").grid(row=2, column=0, sticky="w", pady=4)
entry_jam = tk.Entry(frame_input, width=5)
entry_jam.grid(row=2, column=1, sticky="w", pady=4)
entry_jam.insert(0, "13")

tk.Label(frame_input, text="Menit (0-59):").grid(row=2, column=2, sticky="w", pady=4)
entry_menit = tk.Entry(frame_input, width=5)
entry_menit.grid(row=2, column=3, sticky="w", pady=4)
entry_menit.insert(0, "00")

# Tombol Tambah
btn_tambah = tk.Button(
    frame_input, 
    text="+ Setel Alarm Tenggat PR", 
    command=tambah_pr, 
    bg="#2196F3", 
    fg="white", 
    font=("Arial", 9, "bold"),
    padx=10,
    pady=4
)
btn_tambah.grid(row=3, column=0, columnspan=6, pady=12)

label_status = tk.Label(frame_input, text="", font=("Arial", 9, "italic"))
label_status.grid(row=4, column=0, columnspan=6)

# 2. Area Display HTML (Daftar PR)
html_label = HTMLLabel(root, html="", background="#F5F5F5", height=12)
html_label.pack(fill="both", expand=True, padx=15, pady=(0, 15))

# 3. Jalankan Thread Alarm Latar Belakang
thread_alarm = threading.Thread(target=cek_semua_alarm, daemon=True)
thread_alarm.start()

# Load tampilan awal HTML
perbarui_tampilan_html()

# Jalankan Loop Utama GUI
root.mainloop()