def get_cats_info(path):
    cats = []
    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) != 3:
                    continue
                cat = {
                    "id": parts[0],
                    "name": parts[1],
                    "age": parts[2]
                }
                cats.append(cat)
        return cats
    except FileNotFoundError:
        print("Файл не знайдено.")
        return []

cats_info = get_cats_info("cats.txt")
print(cats_info)
