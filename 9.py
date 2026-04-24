punctuation = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
word_counts = {}
words_with_order = []

while True:
    line = input()
    if line == "":
        break
    
    for word in line.split():
        clean = word.strip(punctuation).lower()
        if clean:
            if clean not in word_counts:
                word_counts[clean] = 0
                words_with_order.append(clean)
            word_counts[clean] += 1


def sort_key(word):
    return (-word_counts[word], words_with_order.index(word))


sorted_words = sorted(words_with_order, key=sort_key)

for word in sorted_words:
    print(word)
    