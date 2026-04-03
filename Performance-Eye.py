import psutil
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

# 🎨 تحديد اللون حسب النسبة
def get_color(percent):
    if percent < 50:
        return "green"
    elif percent < 80:
        return "orange"
    else:
        return "red"

# 💾 حفظ التقرير
def save_report():
    try:
        file = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text File", "*.txt")])
        if not file:
            return

        with open(file, "w", encoding="utf-8") as f:
            f.write(report_text)

        messagebox.showinfo("Success", "✅ تم حفظ التقرير")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# 🔄 تحديث النظام
def update_system_info():
    global report_text

    try:
        ram = psutil.virtual_memory()
        ram_percent = ram.percent
        cpu_percent = psutil.cpu_percent(interval=0.5)

        # تحديث القيم
        ram_bar["value"] = ram_percent
        cpu_bar["value"] = cpu_percent

        ram_label.config(text=f"RAM Usage: {ram_percent}%")
        cpu_label.config(text=f"CPU Usage: {cpu_percent}%")

        # 🎨 تغيير اللون
        style.configure("RAM.Horizontal.TProgressbar",
                        troughcolor="white",
                        background=get_color(ram_percent))

        style.configure("CPU.Horizontal.TProgressbar",
                        troughcolor="white",
                        background=get_color(cpu_percent))

        # 🧾 نص التقرير
        report_text = f"RAM: {ram_percent}%\nCPU: {cpu_percent}%"

    except Exception as e:
        messagebox.showerror("Error", str(e))

    root.after(3000, update_system_info)

# GUI
root = tk.Tk()
root.title("System Monitor Pro")
root.geometry("350x250")

style = ttk.Style()
style.theme_use("default")

title = tk.Label(root, text="💻 System Monitor", font=("Arial", 14))
title.pack(pady=10)

# RAM
ram_label = tk.Label(root, text="RAM Usage: 0%")
ram_label.pack()

ram_bar = ttk.Progressbar(root, length=250, style="RAM.Horizontal.TProgressbar")
ram_bar.pack(pady=5)

# CPU
cpu_label = tk.Label(root, text="CPU Usage: 0%")
cpu_label.pack()

cpu_bar = ttk.Progressbar(root, length=250, style="CPU.Horizontal.TProgressbar")
cpu_bar.pack(pady=5)

# Buttons
btn_start = tk.Button(root, text="Start Monitoring", command=update_system_info)
btn_start.pack(pady=5)

btn_save = tk.Button(root, text="Save Report", command=save_report)
btn_save.pack(pady=5)

report_text = ""

root.mainloop()