materials = [
    {"title": "Git негіздері", "subject": "Бағдарламалау", "format": "PDF"},
    {"title": "Python функциялары", "subject": "Бағдарламалау", "format": "Видео"},
    {"title": "Физика формулалары", "subject": "Физика", "format": "PDF"},
]

def add_material(title, subject, fmt):
    for m in materials:
        if m["title"].lower() == title.lower():
            print("Бұл материал каталогта бар:", title)
            return False
    materials.append({"title": title, "subject": subject, "format": fmt})
    return True

if __name__ == "__main__":
    add_material("Git негіздері", "Бағдарламалау", "PDF")
    add_material("SQL негіздері", "Бағдарламалау", "PDF")
    print("Барлығы:", len(materials))
