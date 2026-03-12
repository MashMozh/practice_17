line = input("Введите слова через пробел: ").lower().split()

collection = {}

for word in line:
    if word in collection:
        collection[word] += 1
    else:
        collection[word] = 1

words = sorted(collection, key=collection.get, reverse=True)

for word in words:
    print(word)
  
