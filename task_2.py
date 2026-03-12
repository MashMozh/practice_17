number = int(input("Введите количество пар слов словаря: "))

collection = {}

for pair in range(number):
    ru, en = input("Введите слова через пробел"
                   "(одна строка=одна пара): ").lower().split()
    collection[ru] = en

phrase = input("Введите фразу для перевода: ").lower().split()

result = []

for word in phrase:
    if word in collection:
        result.append(collection[word])
    else:
        result.append(word)

print(" ".join(result))
