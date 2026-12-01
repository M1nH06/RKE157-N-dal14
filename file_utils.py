import random

def get_random_from_file(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.readlines()
    items = []
    for line in lines:
        new_item = line.strip()
        items.append(new_item)
    random_item = random.choice(items)
    return random_item 