from tkinter import *
from tkinter.ttk import *
import tkinter as tk

class UrunMateryali:
    def __init__(self, window, x, start_row=4):
        self.materyaller = []
        self.yuzdeler = []
        self.start_row = start_row
        self.container = Frame(window)
        # Parent frame uses pack() in main flow, avoid mixing grid/pack on same master
        self.container.pack(anchor='w', padx=10, pady=5)

        header_mat = Label(self.container, text="Materyal", font=("Arial", 12, "bold"))
        header_mat.grid(column=0, row=0, padx=(0,10))
        header_yuz = Label(self.container, text="Yüzde (%)", font=("Arial", 12, "bold"))
        header_yuz.grid(column=1, row=0)

        for i in range(x):
            materyal = Combobox(self.container, width=20)
            materyal["values"] = ("Seçiniz", "Akrilik", "Deri", "Elastan", "İpek", "Keten", "Naylon", "Pamuk", "Polyester", "Polipropilen", "Viskoz", "Yün")
            materyal.current(0)
            materyal.grid(column=0, row=i+1, pady=2, sticky='w')
            self.materyaller.append(materyal)
            # yüzde slider ve değer etiketi
            yuzde = tk.Scale(self.container, from_=0, to=100, orient=HORIZONTAL, length=180, resolution=1)
            yuzde.set(0)
            yuzde.grid(column=1, row=i+1, pady=2, padx=(10,0), sticky='w')
            value_lbl = Label(self.container, text="0%", width=6)
            value_lbl.grid(column=2, row=i+1, padx=(8,0))
            self.yuzdeler.append(yuzde)
            # store label for updates
            if not hasattr(self, 'value_labels'):
                self.value_labels = []
            self.value_labels.append(value_lbl)

        # toplam yüzde gösterge
        self.total_label = Label(self.container, text="Toplam: 0%", font=("Arial", 10, "bold"))
        self.total_label.grid(column=0, row=x+1, columnspan=3, sticky='w', pady=(6,0))

        # bind callbacks
        self._updating = False
        for idx, s in enumerate(self.yuzdeler):
            s.config(command=lambda v, i=idx: self.on_scale_change(i, float(v)))

    def on_scale_change(self, idx, value):
        if self._updating:
            return
        self._updating = True
        try:
            # toplam diğerleri
            total_others = 0
            for i, s in enumerate(self.yuzdeler):
                if i == idx:
                    continue
                total_others += float(s.get())

            allowed = max(0, 100 - int(total_others))
            if int(value) > allowed:
                # sınırla (tam sayı)
                self.yuzdeler[idx].set(allowed)
                value = allowed
            # güncelle label (tam sayı olarak göster)
            iv = int(round(value))
            self.value_labels[idx].config(text=f"{iv}%")
            # güncelle toplam
            total_now = int(total_others) + iv
            self.total_label.config(text=f"Toplam: {total_now}%")
        finally:
            self._updating = False

    def get(self):
        return self.materyaller, self.yuzdeler

    def clear(self):
        self.container.destroy()
        self.materyaller = []
        self.yuzdeler = []
