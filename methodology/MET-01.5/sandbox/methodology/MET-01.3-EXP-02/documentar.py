from perfiles import *
from operaciones import calculate
from series import slope,ac,prefix,sequence,windows
from marco import validate
from plan import group
from catalogo import requirements
from collections import Counter
test_groups={1:'51 52 53 54',2:'47 48 50',3:'33 47 49 50',4:'34 47 50',5:'35 48 50',6:'36 37',7:'38 39 40',8:'41 44 45 46',9:'42 43 59',10:'48 58'}
pd_by_group={1:'01 05 06 12',2:'01 02 03 12',3:'02 03 12',4:'04 05 06 10 12',5:'02 04 05 12',6:'04 07 10 12',7:'01 09 12',8:'01 06 07 11 12',9:'01 08 12',10:'01 02 03 05 07 08 09 10 11 12'}
formulas=[
'|'.join(['s del marco','d excluye ABSENT','e=d−no aplicables','v=OBSERVED+ZERO','n ZERO','n NULL','s−d','n INVALID','n NOT_APPLICABLE','d/s, v/e, v/s']),
'Σx/n|Q-LIN7(0.5)|argmax f|Σwx/Σw|media interior con k=floor(n alfa)|media con k valores de cada extremo sustituidos',
'min x|max x|max−min|SS/n|SS/(n−1)|√(SS/n)|√(SS/(n−1))|s/media|Q3−Q1 tipo 7|mediana de distancias a mediana|s²/media',
'f(t)|f(t)/n|masa puntual f(t)/n|Σ1(x≤t)/n|tipo 1 ceil(np), tipo 7 h=1+(n−1)p, tipo 8 h=(n+1/3)p+1/3|valores únicos ordenados',
'g1=m3/m2^1.5, G1=g1√(n(n−1))/(n−2)|m4/m2², g2=anterior−3, G2=(n−1)((n+1)g2+6)/((n−2)(n−3))|f(0)/n|f([a,b])/n|f([c,d])/n|cardinalidad de argmax f|media−mediana',
'Σ1(x>t)|Σ1(x<t)|Σ1(x=t)|Σ1(x≥t)|Σ1(x≤t)|cinco conteos por línea|rachas x>t con barrera UNKNOWN',
'Σm|Σm/n|mediana m|rango, SS/n, SS/(n−1)|Σx|Σx/n|90Σx/Σm|Σ(90x/m)/n|valores, mediana y masa de 90x/m|n, Σx, Σm, 90Σx/Σm por estrato',
'pares t,x|media en ventana|mediana en ventana|SS/(w−1) en ventana|Σx válido/n válido y n válido/i|medias, diferencia, razón de cambio y solape|Σ(t−t̄)x/SS(t)|Σz_i z_(i+k)/SS(x)|diferencia de medias descriptiva|estados y rachas x>t',
'Q1−1.5 IQR y Q3+1.5 IQR|(x−media)/s|0.6745(x−mediana)/MAD|medias original, recortada, winsorizada y excluida|señal y evidencia por encuentro',
'd/s, v/e, v/s|dos masas regionales|s²|media−mediana|f(0)/n|90Σx/Σm|comparación de ventanas|r_k|escenarios de sensibilidad|media grupo 2−media grupo 1']
functions=['validate '*10,'avg med modes weighted robust robust','limits limits limits var var sd sd cv fences mad dispersion','freq freq freq cdf quant freq','shape shape calculate region region modes calculate','lines lines lines lines lines lines sequence','rates rates rates rates rates rates rates rates rates strata','calculate windows windows windows prefix compare slope ac calculate sequence','fences calculate calculate sensitivity context','diagnosis '*10]
def procedure(key):
    g,j,name=items[key]
    fn=functions[g-1].split()[j-1]
    module='marco' if g==1 else 'perfiles' if g==10 else 'series' if fn in ('sequence','windows','prefix','slope','ac') else 'nucleo' if hasattr(s,fn) else 'operaciones'
    status='DERIVED' if g==10 or key in deps else 'GROUPED' if fn in ('calculate','validate','lines','rates','robust','windows','freq','limits','shape') else 'DIRECT'
    cond=requirements[g-1].split('|')[j-1]
    tests=' '.join('PT-D'+i for i in test_groups[g].split())+' PT-D32 PT-D48'
    domain=', '.join(sorted({c['naturaleza'] for k,c in contracts.items() if rule(k,key)[0] in ('APPLICABLE','CONDITIONAL')}))
    return dict(id=key,procedimiento=name,modulo=module,funcion=fn,parametros=cond,dominio=domain,estado=status,
        formula=formulas[g-1].split('|')[j-1],version=version,pruebas=tests,evidencias='A.json y B.json / perfiles[0] / '+key,
        justificacion='Salida identificada de '+module+'.'+fn+' bajo '+cond,principios=' '.join('PD-'+i for i in pd_by_group[g].split()))
def document():
    catalog=[procedure(k) for k in items]
    save('inventario_conceptual.json',[dict(id=k,nombre=n,familia=f'ED-{g:02}') for k,(g,j,n) in items.items()])
    save('catalogo_procedimientos.json',catalog)
    table('catalogo_procedimientos.csv',catalog)
    table('matriz_correspondencia.csv',catalog)
    mat=matrix()
    table('matriz_aplicabilidad_descriptiva.csv',[r for r in mat if r['elemento'].startswith('ED')])
    table('matriz_aplicabilidad_diagnostica.csv',[r for r in mat if r['elemento'].startswith('DG')])
    variants={'ED-04.05':['Q-EMP','Q-LIN7','Q-HF8'],'ED-05.01':['g1','G1'],'ED-05.02':['curtosis','g2','G2'],'ED-07.04':['rango','varianza descriptiva','varianza muestral'],
        'ED-08.07':['calendario irregular','aparición identificada'],'ED-08.08':['paso registrado uniforme','lag cero'],'ED-09.04':['recorte','winsor','exclusión identificada']}
    table('matriz_aplicabilidad_tecnica.csv',[r|dict(variante=v,criterio=next(c['formula'] for c in catalog if c['id']==r['elemento'])) for r in mat for v in variants.get(r['elemento'],[])])
    table('principios_descriptivos.csv',[dict(id=v['id'],enunciado=v['enunciado'],elementos=' '.join(r['id'] for r in catalog if v['id'] in r['principios'].split())) for v in readcsv('principios_originales.csv')])
    save('contratos_perfiles.json',dict(version=version,CORE=sorted(core),FULL=list(items),CUSTOM='selección explícita más cobertura y cierre de dependencias',dependencias=deps,ejemplo=options(6),estados=[V,NA,INC,BAD,C,UN,NR],diagnosticos=['DESCRIPTIVE','HYPOTHESIS',NA,INC,BAD,UN],parametros='Cada registro remite a configuracion de su perfil. El denominador se interpreta con los componentes de cobertura y de cada salida.'))
    save('contrato_cobertura.json',dict(version=version,identificado='lista ordenada de encuentros esperados de la entidad',cuantitativo='entero no negativo explícito',desconocido='None',identidad='entidad, encuentro, variable y contexto homogéneo',conteos=[items[code(1,i)][2] for i in range(1,11)],conjuntos=['disponibles','elegibles','válidas'],ratios=['d/s','v/e','v/s'],denominador_cero=NA,solicitado_desconocido=UN))
    return catalog
if __name__=='__main__':document()

