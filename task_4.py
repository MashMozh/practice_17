number = int(input("Введите количество "
                   "элементов словаря: "))

collection = {}

for line in range(number):
    words = input("Введите строку(слова через "
                  "пробел): ").lower().split()
    shape = words[0]

    for word in words[1:]:
        collection[word] = shape

main_word = input("Введите предмет для поиска формы: ")

print(collection[main_word])
