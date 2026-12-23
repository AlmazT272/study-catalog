materials = [
    {"title": "Git негіздері", "subject": "Бағдарламалау", "format": "PDF"},
    {"title": "Python функциялары", "subject": "Бағдарламалау", "format": "Видео"},
    {"title": "Физика формулалары", "subject": "Физика", "format": "PDF"},
]

def add_material(title, subject, fmt):
    materials.append({"title": title, "subject": subject, "format": fmt})

def search_by_title(query):
    return [m for m in materials if query.lower() in m["title"].lower()]

if __name__ == "__main__":
    print("Іздеу ('Git'):", search_by_title("Git"))
