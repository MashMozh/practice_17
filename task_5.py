number = int(input("Введите количество родительских отношений: "))

tree = {}

for pair in range(number):
    parent, child = input("Введите пару родитель-ребенок через пробел: ").split()

    if parent not in tree:
        tree[parent] = []

    tree[parent].append(child)

name = input("Введите имя для поиска: ")


def count_descendants(person):
    if person not in tree:
        return 0

    total = 0

    for child in tree[person]:
        total += 1 + count_descendants(child)

    return total


print(count_descendants(name))
