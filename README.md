# 💻 System Monitor Pro

> Real-time RAM & CPU monitoring with dynamic color indicators — built with Python & Tkinter

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![psutil](https://img.shields.io/badge/psutil-latest-green?style=flat-square)
![tkinter](https://img.shields.io/badge/GUI-Tkinter-orange?style=flat-square)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Mac%20%7C%20Linux-purple?style=flat-square)

---
📸 Preview 🖼️ Interface

<img width="352" height="281" alt="Capture" src="https://github.com/user-attachments/assets/87a4806d-d5c9-44de-a8db-c873eb42d668" />

🎥 Demo (How it works)

![Animation2](https://github.com/user-attachments/assets/844483cc-9875-4c74-bd55-9262c169106b)





## ✨ Features

| Feature | Description |
|---|---|
| 📊 Real-time Monitoring | Updates RAM & CPU every 2 seconds automatically |
| 🎨 Dynamic Colors | Color changes based on usage level |
| 💾 Save Report | Export current stats to a `.txt` file |
| 🖥️ Clean GUI | Simple Tkinter interface, zero extra dependencies |

---

## 🎨 Color System

| Color | Usage | Status |
|---|---|---|
| 🟢 Green | Under 50% | ✅ Normal |
| 🟠 Orange | 50% to 80% | ⚠️ Warning |
| 🔴 Red | Above 80% | 🚨 Critical |

---

## 📦 Requirements

- 🐍 Python 3.x
- 📊 `psutil` — for reading system stats
- 🖼️ `tkinter` — built-in with Python (no install needed)

---

## 🚀 Installation & Usage

**1. Clone the repository**
```bash
git clone https://github.com/GHB-BITE/system-monitor.git
cd system-monitor
```

**2. Install dependencies**
```bash
pip install psutil
```

**3. Run the app**
```bash
python "System Monitor Pro.py"
```

**4. Press `Start Monitoring`**
Watch RAM & CPU update every 2 seconds with live color indicators!

---

## 🔍 Core Logic

```python
# 🎨 Color changes based on usage %
def get_color(percent):
    if percent < 50:
        return "green"
    elif percent < 80:
        return "orange"
    else:
        return "red"

# 🔄 Auto-refresh every 2 seconds
root.after(2000, update_system_info)
```

---

## 📁 Project Structure

```
system-monitor/
│
├── System Monitor Pro.py   # Main application
└── README.md               # Documentation
```

---

Built with ❤️ by [GHB-BITE](https://github.com/GHB-BITE)
