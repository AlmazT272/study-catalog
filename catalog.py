materials = [
    {"title": "Git негіздері", "subject": "Бағдарламалау", "format": "PDF"},
    {"title": "Python функциялары", "subject": "Бағдарламалау", "format": "Видео"},
    {"title": "Физика формулалары", "subject": "Физика", "format": "PDF"},
]

def add_material(title, subject, fmt):
    materials.append({"title": title, "subject": subject, "format": fmt})

def filter_materials(subject=None, fmt=None):
    res = materials
    if subject:
        res = [m for m in res if m["subject"].lower() == subject.lower()]
    if fmt:
        res = [m for m in res if m["format"].lower() == fmt.lower()]
    return res

if __name__ == "__main__":
    print("Сүзгі (PDF):", filter_materials(fmt="PDF"))
