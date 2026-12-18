from pre import *
save('despues.json',inventory())
assert get('antes.json')==get('despues.json')
print('OK')