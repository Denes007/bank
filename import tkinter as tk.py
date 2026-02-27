import tkinter as tk
from tkinter import messagebox
import datetime


class Bankszamla:
    def __init__(self, tulajdonos, egyenleg=0):
        self.tulajdonos = tulajdonos
        self.egyenleg = egyenleg
        self.tranzakciok = []

    def befizetes(self, osszeg):
        if osszeg > 0:
            self.egyenleg += osszeg
            self.tranzakciok.append(
                f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Befizetés: +{osszeg} Ft"
            )
            return True
        return False

    def penz_kivetel(self, osszeg):
        if osszeg <= 0 or osszeg > self.egyenleg:
            return False
        self.egyenleg -= osszeg
        self.tranzakciok.append(
            f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - Kivét: -{osszeg} Ft"
        )
        return True


class BankApp:
    def __init__(self, root):
        self.szamlа = Bankszamla("Felhasználó")
        self.root = root
        self.root.title("Bank Alkalmazás")
        self.root.geometry("400x400")

        # Egyenleg címke
        self.egyenleg_label = tk.Label(root, text="Egyenleg: 0 Ft", font=("Arial", 14))
        self.egyenleg_label.pack(pady=10)

        # Összeg beviteli mező
        self.osszeg_entry = tk.Entry(root)
        self.osszeg_entry.pack(pady=5)

        # Befizetés gomb
        self.befizetes_btn = tk.Button(root, text="Befizetés", command=self.befizetes)
        self.befizetes_btn.pack(pady=5)

        # Kivét gomb
        self.kivetel_btn = tk.Button(root, text="Pénz kivétel", command=self.kivetel)
        self.kivetel_btn.pack(pady=5)

        # Tranzakció lista
        self.tranzakcio_lista = tk.Text(root, height=10, width=45)
        self.tranzakcio_lista.pack(pady=10)

    def frissit_egyenleg(self):
        self.egyenleg_label.config(text=f"Egyenleg: {self.szamlа.egyenleg} Ft")

    def befizetes(self):
        try:
            osszeg = float(self.osszeg_entry.get())
            if self.szamlа.befizetes(osszeg):
                messagebox.showinfo("Siker", "Sikeres befizetés!")
                self.frissit_egyenleg()
                self.tranzakcio_frissites()
            else:
                messagebox.showerror("Hiba", "Hibás összeg!")
        except:
            messagebox.showerror("Hiba", "Számot adj meg!")

    def kivetel(self):
        try:
            osszeg = float(self.osszeg_entry.get())
            if self.szamlа.penz_kivetel(osszeg):
                messagebox.showinfo("Siker", "Sikeres pénzfelvétel!")
                self.frissit_egyenleg()
                self.tranzakcio_frissites()
            else:
                messagebox.showerror("Hiba", "Nincs elegendő fedezet vagy hibás összeg!")
        except:
            messagebox.showerror("Hiba", "Számot adj meg!")

    def tranzakcio_frissites(self):
        self.tranzakcio_lista.delete(1.0, tk.END)
        for t in self.szamlа.tranzakciok:
            self.tranzakcio_lista.insert(tk.END, t + "\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = BankApp(root)
    root.mainloop()