materials = [
    {"title": "Git негіздері", "subject": "Бағдарламалау", "format": "PDF"},
    {"title": "Python функциялары", "subject": "Бағдарламалау", "format": "Видео"},
    {"title": "Физика формулалары", "subject": "Физика", "format": "PDF"},
]

def add_material(title, subject, fmt):
    for m in materials:
        if m["title"].lower() == title.lower():
            print("Қайталанатын материал:", title)
            return False
    materials.append({"title": title, "subject": subject, "format": fmt})
    return True

def search_by_title(query):
    return [m for m in materials if query.lower() in m["title"].lower()]

def filter_materials(subject=None, fmt=None):
    res = materials
    if subject:
        res = [m for m in res if m["subject"].lower() == subject.lower()]
    if fmt:
        res = [m for m in res if m["format"].lower() == fmt.lower()]
    return res

if __name__ == "__main__":
    add_material("Git негіздері", "Бағдарламалау", "PDF")
    add_material("SQL негіздері", "Бағдарламалау", "PDF")
    print("Іздеу ('Git'):", search_by_title("Git"))
    print("Сүзгі (Бағдарламалау, PDF):", filter_materials(subject="Бағдарламалау", fmt="PDF"))
