import tkinter as tk

# --- RENK VE STİL TANIMLAMALARI ---
RENK_ARKA_PLAN = "#222222"     # Koyu gri (Pencere)
RENK_EKRAN_ARKA = "#333333"   # Koyu gri (Ekran)
RENK_EKRAN_YAZI = "#FFFFFF"   # Beyaz (Ekran yazısı)
RENK_BUTON_SAYI = "#555555"   # Gri (Sayı butonları)
RENK_BUTON_OPERATOR = "#FF9500" # Turuncu (Operatörler)
RENK_BUTON_ESITTIR = "#FF9500" # Turuncu (Eşittir)
RENK_BUTON_C = "#D4D4D2"      # Açık gri (C butonu)
RENK_BUTON_YAZI = "#FFFFFF"   # Beyaz (Sayı/Operatör yazısı)
RENK_BUTON_C_YAZI = "#000000" # Siyah (C butonu yazısı)
RENK_BUTON_AKTIF = "#777777"  # Fare üstündeyken (Sayılar için)
RENK_OPERATOR_AKTIF = "#FFAA33" # Fare üstündeyken (Operatörler için)
RENK_C_AKTIF = "#EFEFEF"        # Fare üstündeyken (C için)
# --- RENK VE STİL TANIMLAMALARI BİTTİ ---

# 1. 🧩 HESAP GEÇMİŞİNİ KAYDETME FONKSİYONU
def gecmise_kaydet(islem_metni):
    try:
        with open("hesap_gecmisi.txt", "a", encoding="utf-8") as dosya:
            dosya.write(islem_metni + "\n")
    except IOError as e:
        print(f"Dosyaya yazarken bir hata oluştu: {e}")

# 2. TKINTER ANA PENCERESİNİ OLUŞTURMA
root = tk.Tk()
root.title("Hesap Makinesi")

# --- DEĞİŞİKLİK: Arka plan rengi ayarlandı ---
root.configure(bg=RENK_ARKA_PLAN)

# Pencere boyutunu Tkinter'ın otomatik hesaplamasına izin veriyoruz
root.resizable(False, False)

# 3. HESAPLAMA EKRANINI (ENTRY WIDGET) OLUŞTURMA
ekran = tk.Entry(root, 
                 width=20, # Genişliği biraz azalttık, fontla dengelendi
                 justify="right", 
                 font=('Arial', 28, 'bold'), # Yazı tipini büyüttük
                 # --- DEĞİŞİKLİK: Stil ayarları eklendi ---
                 bg=RENK_EKRAN_ARKA,
                 fg=RENK_EKRAN_YAZI,
                 relief='flat', # Kenarlık olmasın
                 borderwidth=0
                )
# --- DEĞİŞİKLİK: Ekranın iç boşlukları (padding) eklendi ---
ekran.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=10)


# 4. BUTON FONKSİYONLARINI TANIMLAMA
# (Bu fonksiyonlar aynı kaldı, değişiklik yok)
def butona_tikla(deger):
    mevcut_metin = ekran.get()
    ekran.delete(0, tk.END)
    ekran.insert(0, mevcut_metin + str(deger))

def temizle():
    ekran.delete(0, tk.END)

def hesapla():
    try:
        ifade = ekran.get()
        sonuc = eval(ifade)
        ekran.delete(0, tk.END)
        ekran.insert(0, str(sonuc))
        kayit_metni = f"{ifade} = {sonuc}"
        gecmise_kaydet(kayit_metni)
    except Exception as e:
        ekran.delete(0, tk.END)
        ekran.insert(0, "Hata")

# 5. BUTONLARI OLUŞTURMA VE YERLEŞTİRME
# --- DEĞİŞİKLİK: Buton stilleri için ayarlar ---
btn_font = ('Arial', 18, 'bold')
btn_width = 5
btn_height = 2
# Dış boşluk (butonlar arası)
btn_padx = 4
btn_pady = 4

# Butonları standart hesap makinesi düzenine göre yerleştiriyoruz

# Satır 1: 7, 8, 9, ÷
tk.Button(root, text="7", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(7),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=1, column=0, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="8", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(8),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=1, column=1, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="9", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(9),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=1, column=2, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="÷", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla('/'),
          bg=RENK_BUTON_OPERATOR, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_OPERATOR_AKTIF
          ).grid(row=1, column=3, padx=btn_padx, pady=btn_pady)

# Satır 2: 4, 5, 6, ×
tk.Button(root, text="4", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(4),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=2, column=0, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="5", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(5),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=2, column=1, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="6", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(6),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=2, column=2, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="×", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla('*'),
          bg=RENK_BUTON_OPERATOR, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_OPERATOR_AKTIF
          ).grid(row=2, column=3, padx=btn_padx, pady=btn_pady)

# Satır 3: 1, 2, 3, -
tk.Button(root, text="1", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(1),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=3, column=0, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="2", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(2),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=3, column=1, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="3", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla(3),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=3, column=2, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="-", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla('-'),
          bg=RENK_BUTON_OPERATOR, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_OPERATOR_AKTIF
          ).grid(row=3, column=3, padx=btn_padx, pady=btn_pady)

# Satır 4: 0 (geniş), ., +, =
tk.Button(root, text="0", width=12, height=btn_height, font=btn_font,
          command=lambda: butona_tikla(0),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=4, column=0, columnspan=2, padx=btn_padx, pady=btn_pady)
tk.Button(root, text=".", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla('.'),
          bg=RENK_BUTON_SAYI, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_BUTON_AKTIF
          ).grid(row=4, column=2, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="+", width=btn_width, height=btn_height, font=btn_font, 
          command=lambda: butona_tikla('+'),
          bg=RENK_BUTON_OPERATOR, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_OPERATOR_AKTIF
          ).grid(row=4, column=3, padx=btn_padx, pady=btn_pady)

# Satır 5: = (geniş), C (sağ altta)
tk.Button(root, text="=", width=12, height=btn_height, font=btn_font,
          command=hesapla,
          bg=RENK_BUTON_ESITTIR, fg=RENK_BUTON_YAZI, relief='flat', activebackground=RENK_OPERATOR_AKTIF
          ).grid(row=5, column=0, columnspan=2, padx=btn_padx, pady=btn_pady)
tk.Button(root, text="C", width=btn_width, height=btn_height, font=btn_font, 
          command=temizle, 
          bg=RENK_BUTON_C, fg=RENK_BUTON_C_YAZI, relief='flat', 
          activebackground=RENK_C_AKTIF, activeforeground=RENK_BUTON_C_YAZI
          ).grid(row=5, column=3, padx=btn_padx, pady=btn_pady)


# 6. PROGRAMI BAŞLATMA
# Pencereyi öne getir ve odaklan (Windows'ta bazen arka planda kalabiliyor)
root.lift()
root.attributes('-topmost', True)
root.after_idle(root.attributes, '-topmost', False)
root.focus_force()

root.mainloop()