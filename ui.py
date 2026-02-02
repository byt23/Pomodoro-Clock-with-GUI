import tkinter as tk
from tkinter import messagebox
import pygame
import os

class AlarmSayac:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro Sayacı")
        self.root.geometry("500x600")
        self.root.configure(bg="#0a0a0a")
        
        pygame.mixer.init()
        self.alarm_dosyasi = "spaceEngine_000.ogg" 

        self.kalan_saniye = 0
        self.calisiyor = False
        self.after_id = None

        self.arayuz_olustur()

    def arayuz_olustur(self):
        # Başlık
        tk.Label(self.root, text="ZAMANLAYICI & ALARM", font=("Consolas", 16, "bold"), 
                 bg="#0a0a0a", fg="#00ff41").pack(pady=25)

        
        ayar_frame = tk.Frame(self.root, bg="#0a0a0a")
        ayar_frame.pack(pady=10)

        spin_stil = {"font": ("Arial", 24, "bold"), "width": 4, "bg": "#1a1a1a", 
                     "fg": "#fff", "bd": 0, "justify": "center", "buttonbackground": "#333"}

        self.h_spin = tk.Spinbox(ayar_frame, **spin_stil, from_=0, to=23)
        self.h_spin.grid(row=0, column=0, padx=10)
        self.m_spin = tk.Spinbox(ayar_frame, **spin_stil, from_=0, to=59)
        self.m_spin.grid(row=0, column=1, padx=10)
        self.s_spin = tk.Spinbox(ayar_frame, **spin_stil, from_=0, to=59)
        self.s_spin.grid(row=0, column=2, padx=10)

        # Büyük Sayaç Ekranı
        self.ekran = tk.Label(self.root, text="00:00:00", font=("Consolas", 70, "bold"), 
                              bg="#0a0a0a", fg="#ffea00")
        self.ekran.pack(pady=40)

        
        btn_frame = tk.Frame(self.root, bg="#0a0a0a")
        btn_frame.pack(pady=20)

        self.btn_start = tk.Button(btn_frame, text="BAŞLAT", command=self.kontrol, 
                                   width=14, height=2, bg="#00d4ff", fg="#000", 
                                   font=("Arial", 11, "bold"), relief="flat", cursor="hand2")
        self.btn_start.grid(row=0, column=0, padx=15)

        
        self.btn_reset = tk.Button(btn_frame, text="SIFIRLA", command=self.sifirla, 
                                   width=14, height=2, bg="#ff0000", fg="#000", 
                                   font=("Arial", 11, "bold"), relief="flat", cursor="hand2")
        self.btn_reset.grid(row=0, column=1, padx=15)

    def kontrol(self):
        if not self.calisiyor:
            if self.kalan_saniye <= 0:
                try:
                    h = int(self.h_spin.get())
                    m = int(self.m_spin.get())
                    s = int(self.s_spin.get())
                    self.kalan_saniye = h * 3600 + m * 60 + s
                except: self.kalan_saniye = 0
            
            if self.kalan_saniye > 0:
                self.calisiyor = True
                self.btn_start.config(text="DURDUR", bg="#ffea00")
                self.say()
            else:
                messagebox.showwarning("Uyarı", "Lütfen bir süre belirleyin!")
        else:
            self.durdur()

    def say(self):
        if self.calisiyor and self.kalan_saniye >= 0:
            h, artan = divmod(self.kalan_saniye, 3600)
            m, s = divmod(artan, 60)
            self.ekran.config(text=f"{h:02d}:{m:02d}:{s:02d}")
            
            if self.kalan_saniye == 0:
                self.alarm_tetikle()
                return

            self.kalan_saniye -= 1
            self.after_id = self.root.after(1000, self.say)

    def alarm_tetikle(self):
        self.calisiyor = False
        self.ekran.config(fg="#ff0000")
        
        
        try:
            pygame.mixer.music.load(self.alarm_dosyasi)
            pygame.mixer.music.play(-1)
        except Exception as e:
            print(f"Ses hatası: {e}")

        # Ekranda uyarı ver ve basınca sussun
        cevap = messagebox.showinfo("ZAMAN DOLDU!", "Alarmı kapatmak için TAMAM'a basın.")
        if cevap == "ok":
            self.sifirla()

    def durdur(self):
        self.calisiyor = False
        if self.after_id: self.root.after_cancel(self.after_id)
        self.btn_start.config(text="DEVAM ET", bg="#00ff41")

    def sifirla(self):
        self.calisiyor = False
        
        pygame.mixer.music.stop()
        
        if self.after_id: self.root.after_cancel(self.after_id)
        self.kalan_saniye = 0
        self.ekran.config(text="00:00:00", fg="#ffea00")
        self.btn_start.config(text="BAŞLAT", bg="#00d4ff")
        self.btn_reset.config(bg="#ff0000", fg="#000")

if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmSayac(root)
    root.mainloop()