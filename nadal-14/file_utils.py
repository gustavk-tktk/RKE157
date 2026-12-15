import random

def get_random_value_from_file(filename):

    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()

    items = []
    for line in lines:
        new_item = line.strip()
        items.append(new_item)

    return random.choice(items)
