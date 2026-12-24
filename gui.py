import tkinter as tk
from tkinter import ttk, messagebox
from catalog import materials, add_material, search_by_title, filter_materials


def refresh_list(items):
    listbox.delete(0, tk.END)
    for m in items:
        listbox.insert(tk.END, f"{m['title']}  |  {m['subject']}  |  {m['format']}")


def on_add():
    title = entry_title.get().strip()
    subject = entry_subject.get().strip()
    fmt = entry_format.get().strip()

    if not title or not subject or not fmt:
        messagebox.showwarning("Ескерту", "Барлық өрістерді толтырыңыз!")
        return

    ok = add_material(title, subject, fmt)
    if not ok:
        messagebox.showerror("Қайталану", f"«{title}» материалы каталогта бар!")
    else:
        entry_title.delete(0, tk.END)
        entry_subject.delete(0, tk.END)
        entry_format.delete(0, tk.END)
        refresh_list(materials)


def on_search():
    query = entry_search.get().strip()
    if not query:
        refresh_list(materials)
    else:
        refresh_list(search_by_title(query))


def on_filter():
    subject = entry_filter_subject.get().strip() or None
    fmt = entry_filter_format.get().strip() or None
    refresh_list(filter_materials(subject, fmt))


def on_reset():
    entry_search.delete(0, tk.END)
    entry_filter_subject.delete(0, tk.END)
    entry_filter_format.delete(0, tk.END)
    refresh_list(materials)


# Негізгі терезе
root = tk.Tk()
root.title("Оқу материалдары каталогы (Нұсқа 16)")
root.geometry("620x480")
root.resizable(False, False)

# --- Материал қосу бөлімі ---
frame_add = ttk.LabelFrame(root, text="Жаңа материал қосу", padding=10)
frame_add.pack(fill="x", padx=10, pady=8)

ttk.Label(frame_add, text="Атауы:").grid(row=0, column=0, sticky="w", padx=4)
entry_title = ttk.Entry(frame_add, width=22)
entry_title.grid(row=0, column=1, padx=4)

ttk.Label(frame_add, text="Пәні:").grid(row=0, column=2, sticky="w", padx=4)
entry_subject = ttk.Entry(frame_add, width=16)
entry_subject.grid(row=0, column=3, padx=4)

ttk.Label(frame_add, text="Формат:").grid(row=1, column=0, sticky="w", padx=4, pady=6)
entry_format = ttk.Entry(frame_add, width=22)
entry_format.grid(row=1, column=1, padx=4, pady=6)

btn_add = ttk.Button(frame_add, text="Қосу", command=on_add)
btn_add.grid(row=1, column=3, sticky="e", padx=4, pady=6)

# --- Іздеу және сүзгі бөлімі ---
frame_search = ttk.LabelFrame(root, text="Іздеу және сүзгі", padding=10)
frame_search.pack(fill="x", padx=10, pady=4)

ttk.Label(frame_search, text="Атауы бойынша:").grid(row=0, column=0, sticky="w", padx=4)
entry_search = ttk.Entry(frame_search, width=22)
entry_search.grid(row=0, column=1, padx=4)
ttk.Button(frame_search, text="Іздеу", command=on_search).grid(row=0, column=2, padx=4)

ttk.Label(frame_search, text="Пән:").grid(row=1, column=0, sticky="w", padx=4, pady=6)
entry_filter_subject = ttk.Entry(frame_search, width=22)
entry_filter_subject.grid(row=1, column=1, padx=4, pady=6)

ttk.Label(frame_search, text="Формат:").grid(row=1, column=2, sticky="w", padx=4, pady=6)
entry_filter_format = ttk.Entry(frame_search, width=12)
entry_filter_format.grid(row=1, column=3, padx=4, pady=6)

ttk.Button(frame_search, text="Сүзгілеу", command=on_filter).grid(row=1, column=4, padx=4)
ttk.Button(frame_search, text="Барлығы", command=on_reset).grid(row=0, column=4, padx=4)

# --- Тізім бөлімі ---
frame_list = ttk.LabelFrame(root, text="Материалдар тізімі", padding=10)
frame_list.pack(fill="both", expand=True, padx=10, pady=8)

listbox = tk.Listbox(frame_list, font=("Segoe UI", 10))
listbox.pack(fill="both", expand=True)

refresh_list(materials)
root.mainloop()
