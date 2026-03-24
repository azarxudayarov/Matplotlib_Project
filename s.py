import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import numpy as np


# ========================
# Matplotlib funksiyası
# ========================
def show_sales_graph():
    try:
        years = [2023, 2024, 2025, 2026]
        mercedes = [int(e.get()) for e in mercedes_entries]
        bmw = [int(e.get()) for e in bmw_entries]
        audi = [int(e.get()) for e in audi_entries]

        x = np.arange(len(years))  # illərin indeksləri
        width = 0.25  # bar eni

        fig, ax = plt.subplots(figsize=(10, 6))

        # Bar chart
        bars1 = ax.bar(x - width, mercedes, width, label='Mercedes', color='#FF5733')
        bars2 = ax.bar(x, bmw, width, label='BMW', color='#33C1FF')
        bars3 = ax.bar(x + width, audi, width, label='Audi', color='#75FF33')

        # Annotasiyalar
        for bars in [bars1, bars2, bars3]:
            for bar in bars:
                height = bar.get_height()
                ax.annotate(f'{height}',
                            xy=(bar.get_x() + bar.get_width() / 2, height),
                            xytext=(0, 3),  # bir az yuxarı
                            textcoords="offset points",
                            ha='center', va='bottom')

        ax.set_xlabel("İllər")
        ax.set_ylabel("Satış Sayı")
        ax.set_title("Avtomobil Satışları (2023-2026)")
        ax.set_xticks(x)
        ax.set_xticklabels(years)
        ax.legend()
        ax.grid(axis='y', linestyle='--', alpha=0.7)

        # Toplam satışları göstər
        total_sales = [mercedes[i] + bmw[i] + audi[i] for i in range(len(years))]
        for i, total in enumerate(total_sales):
            ax.text(i, max(mercedes[i], bmw[i], audi[i]) + 5, f'Total: {total}', ha='center', color='purple',
                    fontweight='bold')

        plt.tight_layout()
        plt.show()
    except ValueError:
        messagebox.showerror("Xəta", "Zəhmət olmasa bütün sahələri doldurun və rəqəm daxil edin!")


# ========================
# Tkinter GUI
# ========================
root = tk.Tk()
root.title("Avtomobil Satışları Analizi")
root.geometry("550x300")

tk.Label(root, text="2023-2026 üçün Avtomobil Satışlarını Daxil Edin", font=("Arial", 12)).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

years = [2023, 2024, 2025, 2026]

# Mercedes
tk.Label(frame, text="Mercedes").grid(row=0, column=0, padx=5)
mercedes_entries = [tk.Entry(frame, width=5) for _ in years]
for i, e in enumerate(mercedes_entries):
    e.grid(row=0, column=i + 1, padx=5)

# BMW
tk.Label(frame, text="BMW").grid(row=1, column=0, padx=5)
bmw_entries = [tk.Entry(frame, width=5) for _ in years]
for i, e in enumerate(bmw_entries):
    e.grid(row=1, column=i + 1, padx=5)

# Audi
tk.Label(frame, text="Audi").grid(row=2, column=0, padx=5)
audi_entries = [tk.Entry(frame, width=5) for _ in years]
for i, e in enumerate(audi_entries):
    e.grid(row=2, column=i + 1, padx=5)

tk.Button(root, text="Qrafiki Göstər", command=show_sales_graph, bg="green", fg="white", font=("Arial", 12)).pack(
    pady=20)

root.mainloop()


