def sort_str(text):
  '''converts the string into a character list, sorts , converts it back into a string'''
  chars = list(text)
  chars.sort()
  return " ".join(chars)

if __name__ == "__main__":
    text = input()
    result = sort_str(text)
    print(result)
    