import re
text = input('Ввод:')

point = '.'
exc = '!'
quest = '?'
count_p = text.count(point)
count_q = text.count(quest)
count_e = text.count(exc)
summ = count_p + count_q + count_e

sent = re.findall(r'[^.!?]+[.!?]', text)
for s in sent:
    print(s.strip())

print('Предложений в тексте:', summ)

