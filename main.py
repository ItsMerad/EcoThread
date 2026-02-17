from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from UrunMateryali import UrunMateryali
from hesaplama import Hesaplama
from PIL import Image, ImageTk
import os

# Kategori tanımları ve ortalama ağırlıklar (kg)
PRODUCT_CATEGORIES = {
    "T-Shirt": 0.20,
    "Elbise": 0.50,
    "Ayakkabı": 0.80,
    "Pantolon": 0.60,
    "Çanta": 0.40,
    "Aksesuar": 0.05,
    "Ceket": 0.90,
    "Kazak": 0.50,
    "Şapka": 0.08,
    "Çorap": 0.03,
    "Diğer": 0.30,
}

# NOTE: Old single-screen helpers removed — flow uses frame-based screens below.

# Reset
def reset():
    # Temizle: varsa oluşturulan urun nesnesini kaldır ve başlangıç ekranına dön
    if 'urun' in globals():
        try:
            urun.clear()
            del globals()['urun']
        except Exception:
            pass
    hide_all_frames()
    show_start()

# NOTE: Old single-screen hesapla removed — use calculate_from_materials() in flow.

# Uygulama Çerçevesi
window = Tk()
window.title("EcoThread - Sürdürülebilir Moda Etki Hesaplayıcı")
window.geometry('900x600')

# Üst alan: logo ve reset
top_frame = Frame(window)
top_frame.pack(fill='x', padx=10, pady=8)

img_path = os.path.join(os.path.dirname(__file__), "icon.png")
try:
    image = Image.open(img_path)
except Exception:
    image = Image.new("RGB", (200, 200), color=(230, 230, 230))
image = image.resize((140, 140))
img = ImageTk.PhotoImage(image)
logo = Label(top_frame, image=img)
logo.pack(side='left', padx=6, pady=2)

rst = Button(top_frame, text="Reset", command=reset)
rst.pack(side='left')

# Frame'ler: başlangıç, kategori, materyal, sonuç
start_frame = Frame(window)
category_frame = Frame(window)
materials_frame = Frame(window)
result_frame = Frame(window)

def hide_all_frames():
    for f in (start_frame, category_frame, materials_frame, result_frame):
        f.pack_forget()

def show_start():
    hide_all_frames()
    # Açılış açıklaması ve başla butonu
    for w in start_frame.winfo_children():
        w.destroy()
    title_lbl = Label(start_frame, text="Bir Ürün, Binlerce Damla Tasarruf.", font=("Arial", 16, "bold"))
    title_lbl.pack(pady=(8,4))
    desc = Label(start_frame, text=("Yeni bir ürün üretmek yerine var olanı hayata döndürerek ne kadar su tasarrufu sağladığınızı biliyor musunuz? "
                           "Yazılımımızla etkinizi ölçün, sürdürülebilirliği somutlaştırın."), wraplength=760, justify=LEFT, font=("Arial", 12))
    desc.pack(pady=6)
    start_btn = Button(start_frame, text="Etkimi Gör", command=show_categories, width=20)
    start_btn.pack(pady=12)
    start_frame.pack(fill='both', expand=True)

def show_categories():
    hide_all_frames()
    for w in category_frame.winfo_children():
        w.destroy()
    lbl = Label(category_frame, text="Kategori seçin", font=("Arial", 14))
    lbl.pack(pady=6)
    lb = Listbox(category_frame, height=10)
    for cat in PRODUCT_CATEGORIES.keys():
        lb.insert('end', cat)
    lb.pack(padx=20)

    def on_next():
        sel = lb.curselection()
        if not sel:
            messagebox.showwarning("Uyarı", "Lütfen bir kategori seçin")
            return
        kategori = lb.get(sel[0])
        show_materials(kategori)

    next_btn = Button(category_frame, text="İleri", command=on_next)
    next_btn.pack(pady=8)
    back_btn = Button(category_frame, text="Geri", command=show_start)
    back_btn.pack()
    category_frame.pack(fill='both', expand=True)

def show_materials(kategori):
    hide_all_frames()
    for w in materials_frame.winfo_children():
        w.destroy()

    header = Label(materials_frame, text=f"Kategori: {kategori}", font=("Arial", 14, 'bold'))
    header.pack(pady=6)

    info_frame = Frame(materials_frame)
    info_frame.pack(pady=4)
    lbl_count = Label(info_frame, text="Materyal sayısı:")
    lbl_count.grid(column=0, row=0, padx=4)
    count_entry = Entry(info_frame, width=4)
    count_entry.grid(column=1, row=0, padx=4)

    lbl_weight = Label(info_frame, text="Ağırlık (kg):")
    lbl_weight.grid(column=2, row=0, padx=4)
    weight_entry = Entry(info_frame, width=8)
    weight_entry.grid(column=3, row=0, padx=4)
    # ön-doldur ortalama
    if kategori in PRODUCT_CATEGORIES:
        weight_entry.insert(0, str(PRODUCT_CATEGORIES[kategori]))

    def on_create():
        cnt = count_entry.get()
        try:
            i = int(cnt)
            if i <= 0:
                raise ValueError
        except Exception:
            messagebox.showerror("Hata", "Materyal sayısı pozitif tam sayı olmalı")
            return
        # oluştur
        global urun
        if 'urun' in globals():
            try:
                urun.clear()
            except Exception:
                pass
        urun = UrunMateryali(materials_frame, i, start_row=2)
        # store weight_entry reference for hesapla
        materials_frame.weight_entry = weight_entry
        materials_frame.count_entry = count_entry
        # show hesapla butonu
        hesapla_btn.pack(pady=6)

    create_btn = Button(info_frame, text="Materyalleri Oluştur", command=on_create)
    create_btn.grid(column=4, row=0, padx=6)

    hesapla_btn = Button(materials_frame, text="Hesapla", command=lambda: calculate_from_materials(materials_frame))

    back_btn = Button(materials_frame, text="Geri", command=show_categories)
    back_btn.pack(side='bottom', pady=6)

    materials_frame.pack(fill='both', expand=True)

def calculate_from_materials(frame):
    # read weight
    try:
        total_agırlık = float(frame.weight_entry.get())
        if total_agırlık <= 0:
            raise ValueError
    except Exception:
        messagebox.showerror("Hata", "Geçersiz ağırlık")
        return
    if 'urun' not in globals():
        messagebox.showerror("Hata", "Lütfen önce materyalleri oluşturun")
        return
    materyaller, yuzdeler = urun.get()
    hesaplama_instance = Hesaplama()
    toplam_karbon = 0
    toplam_su = 0
    toplam_yuzde = 0
    for s in yuzdeler:
        try:
            val = float(s.get())
        except Exception:
            messagebox.showerror("Hata", "Yüzdelik değerleri okunamadı")
            return
        toplam_yuzde += val

    if abs(toplam_yuzde - 100.0) > 0.01:
        ans = messagebox.askyesno("Yüzde Toplamı", f"Yüzdelerin toplamı {toplam_yuzde}%. Toplam 100% değil. Devam edilsin mi?")
        if not ans:
            return

    for i in range(len(materyaller)):
        mat_id = materyaller[i].current()
        yuzde = float(yuzdeler[i].get())
        miktar = yuzde / 100 * total_agırlık
        toplam_karbon += hesaplama_instance.karbon_hesaplama(miktar, mat_id)
        toplam_su += hesaplama_instance.su_hesapla(miktar, mat_id)

    show_results(toplam_su, toplam_karbon)

def show_results(su, karbon):
    hide_all_frames()
    for w in result_frame.winfo_children():
        w.destroy()
    lbl = Label(result_frame, text="Hesaplama Sonucu", font=("Arial", 14, 'bold'))
    lbl.pack(pady=8)
    out1 = Label(result_frame, text=f"Kazanılan Su: {su:.2f} litre", font=("Arial", 12))
    out1.pack(pady=4)
    out2 = Label(result_frame, text=f"Kazanılan Karbon: {karbon:.2f} kg", font=("Arial", 12))
    out2.pack(pady=4)

    def tekrar():
        # temizle
        if 'urun' in globals():
            try:
                urun.clear()
                del globals()['urun']
            except Exception:
                pass
        show_start()

    tekrar_btn = Button(result_frame, text="Tekrar Hesapla", command=tekrar)
    tekrar_btn.pack(pady=6)
    kapat_btn = Button(result_frame, text="Kapat", command=window.destroy)
    kapat_btn.pack()
    result_frame.pack(fill='both', expand=True)

# Başlat
show_start()

window.mainloop()
