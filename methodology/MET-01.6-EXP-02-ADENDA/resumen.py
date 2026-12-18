from verificarA import *
save('cobertura.json',evaluate(get('plan.json'),get('uno.json'),get('dos.json')))
print(get('cobertura.json')['estado'])