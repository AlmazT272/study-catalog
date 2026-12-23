materials = [
    {"title": "Git негіздері", "subject": "Бағдарламалау", "format": "PDF"},
    {"title": "Python функциялары", "subject": "Бағдарламалау", "format": "Видео"},
    {"title": "Физика формулалары", "subject": "Физика", "format": "PDF"},
]

def add_material(title, subject, fmt):
    materials.append({"title": title, "subject": subject, "format": fmt})

def show_all():
    for m in materials:
        print(f"{m['title']} | {m['subject']} | {m['format']}")

if __name__ == "__main__":
    show_all()
