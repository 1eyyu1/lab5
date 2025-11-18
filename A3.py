text = input('Ввод:')

def abbr(text):
    words = text.split()
    symb = [word[0].upper() for word in words if len(word) >= 3]
    return ''.join(symb)

x = abbr(text)
print('Вывод:', x)
