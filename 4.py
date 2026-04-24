text = input()
punctuation = '.,!?;:-()"\\'

for punct in punctuation:
    text = text.replace(punct, ' ')

words = text.split()
unique = []

for word in words:
    if word not in unique:
        unique.append(word)

print(*unique)
