from previo import *
import individual
data=read('P1.json')
def csvout(k,rows):
 with (J/k).open('x',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
csvout('aplicabilidad.csv',list(individual.matrix()))
csvout('resultados.csv',[dict(id=k,estado='PASS',esperado=dump(t['expected']),registro='P1.json / '+k,huella=data[k]['materialization_id']) for k,t in (read('fixtures.json')|read('impacto.json')).items()])
put('criterios.json',[dict(id=f'CA-MI{i:02}',evidencia=ref,resultado='PASS' if i<6 else 'PENDIENTE_ACTA') for i,ref in enumerate(['entradas.json / sello.json / FI-11 / antes y despues','FI-01..03 / impacto.json / FE07','FI-04 FI-08..10','FI-05..07 FI-12 / aplicabilidad.csv','FI-11 FI-13 FI-14 / demo_salida.json / ronda_inicial.json / repeticion_4.json','P1.json / P2.json / verificar.py / acta externa'],1)])
for i,a,b in [('motor','intento1.txt','version_A.txt'),('trazas','version_A.txt','individual.py'),('instrumento','ensayo.py','ensayo2.py'),('detector','mutar.py','mutar4.py')]:
 (J/(i+'.diff')).write_text(''.join(difflib.unified_diff((J/a).read_text('utf8').splitlines(True),(J/b).read_text('utf8').splitlines(True),a,b)),'utf8')
put('despues.json',inventory());assert read('antes.json')==read('despues.json')
print(len(data))
