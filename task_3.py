number = int(input("Введите количество элементов словаря: "))

collection = {}

for pair in range(number):
    word1, word2 = input("Введите пару "
                         "антонимов через пробел: ").lower().split()
    collection[word1] = word2
    collection[word2] = word1

word = input("Введите слово для поиска: ").lower()

if word in collection:
    print(collection[word])
else:
    print(word)
  
