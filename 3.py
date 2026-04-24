text = input()

punctuation = '.,!?;:-()"\\'

for punct in punctuation:
    text = text.replace(punct, ' ')

words = text.split()

print(*words)
