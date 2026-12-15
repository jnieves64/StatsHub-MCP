from base import *
from entrada import cat,applicable
from diagnostico import names,metrics,limits
spec="""1|Cobertura|d/s, v/e, v/s|estados|s,e|fracción|marco declarado|01 02 28
2|Media|Σx/n|numérico|n|x|n≥1|03 07
2|Mediana|centro o semisuma central|numérico|1 o 2|x|n≥1|04 07
2|Modas|argmax f(x)|nominal o numérico|ninguno|x|todos los empates|05
2|Media ponderada|Σwx/Σw|numérico|Σw|x|pesos finitos ≥0, suma positiva|06
2|Media recortada|Σ interior/(n−2k)|numérico|n−2k|x|k=floor(nα), 0≤α<0.5|07
2|Media winsorizada|Σ clamp interior/n|numérico|n|x|k=floor(nα), 0≤α<0.5|07 29
3|Varianza descriptiva|SS/n|numérico|n|x²|n≥1|08 23
3|Varianza muestral|SS/(n−1)|numérico|n−1|x²|n≥2|09 23 29
3|Desviación descriptiva|√(SS/n)|numérico|n|x|n≥1|10
3|Desviación muestral|√(SS/(n−1))|numérico|n−1|x|n≥2|10
3|CV|s/media|razón|media|adimensional|media positiva, n≥2|11
3|Índice de dispersión|s²/media|conteo|media|eventos|media positiva, n≥2|12
3|IQR|Q75−Q25|numérico|ninguno|x|Q-LIN7|13 27
3|MAD|mediana de distancias absolutas a la mediana|numérico|ninguno|x|n≥1|13
3|MAD_N|1.4826 MAD|numérico|ninguno|x|sin asumir normalidad|13
4|Frecuencia absoluta|Σ1(x=t)|discreto|ninguno|observaciones|soporte observado|14
4|Frecuencia relativa y masa|f(t)/n|discreto|n|fracción|soporte observado|14
4|Distribución acumulada|Σ1(x≤t)/n|ordenable|n|fracción|umbral t|15
4|Q-EMP|x[max(1,ceil(np))]|ordenable|ninguno|x|p en [0,1]|04 16
4|Q-LIN7|h=1+(n−1)p|numérico|ninguno|x|p en [0,1]|16
4|Q-HF8|h=(n+1/3)p+1/3|numérico|ninguno|x|p en [0,1]|16
5|Momento central|Σ(x−media)^r/n|numérico|n|x^r|r=2,3,4|17 18
5|Asimetría g1|m3/m2^1.5|numérico|m2^1.5|adimensional|m2>0|17
5|Asimetría G1|√(n(n−1)) g1/(n−2)|numérico|n−2|adimensional|n≥3, m2>0|17
5|Exceso g2|m4/m2²−3|numérico|m2²|adimensional|m2>0|18
5|Exceso G2|(n−1)((n+1)g2+6)/((n−2)(n−3))|numérico|(n−2)(n−3)|adimensional|n≥4, m2>0|18
5|Masa en cero|f(0)/n|numérico|n|fracción|ceros confirmados|19
5|Concentración|Σ1(a≤x≤b)/n|numérico|n|fracción|a≤b|29
5|Brecha central|media−mediana|numérico|ninguno|x|n≥1|29
6|Cumplimiento|Σ1(x op t)|numérico|ninguno|observaciones|op en > ≥ = ≤ <|20
7|Producción y exposición medias|Σeventos/n, Σmin/n|conteo|n|eventos y min|todas positivas las exposiciones|21
7|R90 acumulado|90Σeventos/Σmin|conteo individual|Σmin|eventos/90 min|min>0|21
7|R90 medio|Σ(90 eventos/min)/n|conteo individual|min y n|eventos/90 min|min>0|21
8|Ventana retrospectiva|f(x[i−w+1:i] inclusivo)|numérico|según f|x o x²|w entero positivo, media mediana varianza|22 23
8|Comparación|b−a, (b−a)/a|numérico|a|x y fracción|ventanas semiabiertas, a≠0 para razón|24 26
8|Pendiente|Σ(t−t̄)(x−media)/SS(t)|numérico|SS(t)|x/paso|eje regular identificado|25
8|Autocorrelación|Σz_i z_(i+k)/SS(x), z=x−media|numérico|SS(x)|adimensional|1≤k<n entero, SS>0|25
9|Tukey|Q1−1.5 IQR, Q3+1.5 IQR|numérico|ninguno|x|Q-LIN7, fuera estrictamente|27
9|Z|(x−media)/s|numérico|s|adimensional|s>0|27
9|Z modificada|0.6745(x−mediana)/MAD|numérico|MAD|adimensional|MAD>0|27
10|Informe integrado|DG-01 a DG-10 en paralelo|por dimensión|por indicador|mixta|sin puntuación|29"""
principles="""Toda estadística deberá identificar la muestra sobre la cual se calculó.
Ninguna medida aislada representará completamente el comportamiento de una variable.
La tendencia central deberá acompañarse de medidas de dispersión.
Los conteos conservarán su distribución empírica discreta.
Los ceros confirmados formarán parte de la distribución.
Los datos desconocidos no se tratarán como ceros.
El orden cronológico de las observaciones deberá conservarse.
Los valores extremos no se eliminarán automáticamente.
Las estadísticas absolutas y normalizadas se analizarán separadamente.
La frecuencia histórica no se interpretará automáticamente como probabilidad futura.
Los diagnósticos serán indicadores de investigación, no conclusiones predictivas definitivas.
Todos los procedimientos deberán ser reproducibles, versionados y matemáticamente trazables."""
links=[('1 10','01 02 28 29','06 07','04 08'),('2 3 5 10','03 09 17 18 29','03','10 11'),('2 3','03 04 05 06 07 08 09 10 11 12 13','03 04','11'),('4 6','14 15 16 20','01 04','11'),('4 5','02 14 19','06','05'),('1','01 02 19','06','05'),('8','22 23 24 25 26','02 06','09'),('9','07 13 27','06','07'),('7','21','03 06','06'),('4 6','14 15 20','01','10'),('10','26 29','02','10'),('1 2 3 4 5 6 7 8 9 10','30','01 02 03 04 05 06 07 08','01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16')]
def codes(p,s): return ' '.join(p+k for k in s.split())
def build():
    procedures=[]
    for j,line in enumerate(spec.splitlines(),1):
        g,name,formula,domain,den,unit,params,tests=line.split('|')
        procedures.append(dict(id=f'D-{j:02}',familia=f'ED-{int(g):02}',definicion=name,formula=formula,dominio=domain,denominador=den,unidad=unit,requisitos='Muestra compatible y validada. '+params,parametros=params,estados='DESCRIPTIVE INVALID NOT_APPLICABLE INCOMPLETE UNVERIFIED',version='1.0.0',fuente='MET-01.3-EXP-01 §8',limitaciones='Solo muestra observada. '+params,pruebas=codes('PT-D',tests)))
    table('catalogo_procedimientos.csv',procedures)
    save('catalogo_procedimientos.json',procedures)
    matrix=[]
    for k,r in cat.items():
        families=applicable(k)
        matrix.append(dict(id=k,version=r['version'],dominio=r['naturaleza'],unidad=r['unidad'],**{f'ED-{i:02}':'condicional' if i in families else 'no aplica' for i in range(1,11)},limites={'instante':'periodo y reloj, sin promediar minutos','categoría':'modas y masas nominales','conteo':'R90 solo individual con minutos positivos','binaria':'sin índice de conteo','proporción':'sin sumar proporciones','modelo':'estimación separada','duración':'minutos, sin índice de conteo'}[r['naturaleza']]))
    table('matriz_aplicabilidad.csv',matrix)
    pd=[]
    for i,(text,(families,tests,ex,ca)) in enumerate(zip(principles.splitlines(),links),1):
        pd.append(dict(id=f'PD-{i:02}',enunciado=text,procedimientos=' '.join(p['id'] for p in procedures if int(p['familia'][-2:]) in map(int,families.split())),pruebas=codes('PT-D',tests),controles=codes('EX-D',ex),criterios=codes('CA-D',ca)))
    table('principios_descriptivos.csv',pd)
    save('dimensiones_diagnosticas.json',dict(version='1.0.0',estados=['DESCRIPTIVE','HYPOTHESIS','NOT_APPLICABLE','INCOMPLETE','INVALID','UNVERIFIED'],dimensiones=read('A.json')['diagnostico']))
    return procedures,pd

