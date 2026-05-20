import tkinter as tk

def buton_tikla(karakter):
    mevcut = ekran.get()
    
    # C butonuna basılırsa ekranı temizle
    if karakter == "C":
        ekran.delete(0, tk.END)
        
    # Eşittir butonuna basılırsa işlemleri senin mantığınla kontrol et
    elif karakter == "=":
        # Ekrandaki yazıda hangi işlemin olduğunu buluyoruz
        if "+" in mevcut:
            sayilar = mevcut.split("+") # Yazıyı + işaretinden ikiye bölüyoruz
            sonuc = float(sayilar[0]) + float(sayilar[1])
        elif "-" in mevcut:
            sayilar = mevcut.split("-")
            sonuc = float(sayilar[0]) - float(sayilar[1])
        elif "*" in mevcut:
            sayilar = mevcut.split("*")
            sonuc = float(sayilar[0]) * float(sayilar[1])
        elif "/" in mevcut:
            sayilar = mevcut.split("/")
            if float(sayilar[1]) != 0:
                sonuc = float(sayilar[0]) / float(sayilar[1])
            else:
                sonuc = "0'a bölünemez!"
                
        # Hesaplanan sonucu ekrana yazdırıyoruz
        ekran.delete(0, tk.END)
        ekran.insert(tk.END, str(sonuc))
        
    # Sayılara veya işlem sembollerine basılırsa ekrana yan yana yazdır
    else:
        ekran.insert(tk.END, karakter)

# Ana pencereyi oluşturuyoruz
pencere = tk.Tk()
pencere.title("Hesap Makinesi")
pencere.geometry("300x400")  # Pencere boyutu
pencere.configure(bg="#202020")  # Arka plan rengi (Koyu Tema)

# Hesap makinesinin ekranı
ekran = tk.Entry(pencere, font=("Cascadia Code", 20), justify="right", bd=10, insertwidth=4, bg="#101010", fg="white")
ekran.pack(fill=tk.BOTH, ipadx=8, ipady=15, padx=10, pady=10)

# Butonların düzeni (Izgara sistemi)
butonlar = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "=", "+"]
]

# Butonları ekrana yerleştirme döngüsü
for satir in butonlar:
    cerceve = tk.Frame(pencere, bg="#202020")
    cerceve.pack(expand=True, fill="both")
    for karakter in satir:
        bg_renk = "#333333" if karakter not in ["C", "="] else ("#d9534f" if karakter == "C" else "#5cb85c")
        
        btn = tk.Button(cerceve, text=karakter, font=("Cascadia Code", 18), 
                        bg=bg_renk, fg="white", activebackground="#555555", activeforeground="white",
                        command=lambda k=karakter: buton_tikla(k))
        btn.pack(side=tk.LEFT, expand=True, fill="both", padx=3, pady=3)

# Programı başlat
pencere.mainloop()