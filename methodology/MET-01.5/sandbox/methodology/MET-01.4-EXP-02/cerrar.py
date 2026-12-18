from base4 import *
from verificar import tests,package,read,meta
import difflib,zipfile
src=X.parent/'MET-01.4'
deps()
def inventory():
 return {str(p.relative_to(M).as_posix()):sha(p.read_bytes()) for d in [A,B,C,src] for p in d.rglob('*') if not set(p.parts)&{'.venv','__pycache__','tmpva8h63pl'} and not p.lstat().st_file_attributes&1024 and p.is_file()}
after=inventory()
save(X/'despues.json',after)
assert after==load(X/'antes.json')
for p in [*docs,src/'MET-01.4_evidencias_auditoria.zip']:
 assert meta(p.read_bytes())==load(X/'entradas.json')[p.name]
for f in ['motor4.py','api4.py','mutar.py','ensayo.py']:
 assert (X/f).read_bytes()==(X/'_corregido'/f).read_bytes()
 assert (src/f).read_bytes()==(X/'_original'/f).read_bytes()
patch=''.join(''.join(difflib.unified_diff((src/n).read_text(encoding='utf-8-sig').splitlines(True),(X/n).read_text(encoding='utf-8-sig').splitlines(True),'EXP-01/'+n,'EXP-02/'+n)) for n in ('motor4.py','api4.py','ensayo.py','mutar.py','aplicabilidad.csv'))
(X/'cambios.diff').write_text(patch,encoding='utf8')
tests()
assert (X/'regresiones.csv').read_bytes()==(src/'regresiones.csv').read_bytes()
for k in ('PT','EX'):
 assert (X/('original_'+k+'.csv')).read_bytes()==(X/('corregido_'+k+'.csv')).read_bytes()
criteria=['Entradas, CRC, manifiestos, inventarios antes y después','PC01–04 y contraste temporal','PC05–08 y anclaje con última inválida','PC09–12. Validación, expansión, caché y revisiones','PC13–16. Signo aislado, conteos y no finitos','PC17–20, funcional.csv, contraste_DC.csv y cambios_matriz.csv','20 PC contra sello previo','5 MC con aserción y huella del mutante','12 FM, 40 PT, 10 EX, 15 MUT y 652 históricas','Procesos A y B, integridad y verificador independiente']
table(X/'criterios.csv',[dict(id=f'CA-C{i:02}',estado='PASS',control=v) for i,v in enumerate(criteria,1)])
findings=['Índices sin acreditar dejan incompletos solo los procedimientos dependientes.','Continuidad diferenciada por cuatro ejes y huecos explícitos.','Marco esperado separado de estadísticas válidas.','Posiciones previas al filtro y eje elegible separado.','Recencia anclada incluso si la última seleccionada carece de valor válido.','Se valida antes de consultar la caché y tras cambios en ampliación.','Separación de validadores. Ningún contrato actual admite valores negativos.','Cobertura de las diez clases de dominio y unidad y 172 pares.']
table(X/'hallazgos.csv',[dict(id=f'HA-{i}',tratamiento=v,estado='Contraste local, pendiente de auditoría') for i,v in enumerate(findings,19)])
t=read('rendimiento.csv')
old=float(t[0]['mediana']);new=float(t[-1]['mediana'])
report=f"""# MET-01.4-EXP-02 · Dictamen experimental PASS
Ámbito sintético. Se preserva el dictamen histórico PARTIAL de MET-01.4-D y el PASS experimental previo. Madurez N2. Ningún cierre formal. Las comprobaciones independientes se limitan a los datos y casos ejercitados. No hay predicción ni validación comercial.

## Entradas y método
Se comprobaron tamaño y SHA-256 de las normas v1.0.0 y del ZIP de EXP-01, CRC y correspondencia con los archivos originales. Ver entradas.json. Antes y después coinciden {len(after)} archivos de las cuatro investigaciones, excluyendo entornos, cachés y el temporal restringido. Se trabajó en copias verificadas. Sin red, OAuth, StatsHub, instalaciones, datos reales ni transferencias. El lanzador dirige base4.X a EXP-02. Los directorios privados de ejecución contienen copias y se excluyen del paquete. Código corregido 1.0.1. El sello conserva las huellas previas de los originales y oráculos.

## Correcciones y criterios
{chr(10).join('- CA-C%02d PASS — %s'%(i,v) for i,v in enumerate(criteria,1))}

{chr(10).join('- HA-%d — %s'%(i,v) for i,v in enumerate(findings,19))}

Las posiciones de APPEARANCE proceden del campo appearance o de un vector acreditado para D antes de filtrar. ELIGIBLE_APPEARANCE utiliza E antes de separar I. MATCH usa el orden de R y CALENDAR días UTC. Se requiere que el invocante aporte posiciones verdaderas y un marco cronológico. Se conserva EXCLUDED como interrupción de ambos límites. GAP, UNKNOWN, ABSENT, NULL e INVALID no confirman HIT ni MISS y pueden prolongar solo el límite superior. NA estructural corta ambas rachas. Las series discontinuas inhiben el uso de ACF comprimida. La cobertura y el perfil mantienen los denominadores de sus propios marcos. Un día calendario sin hora separadora suficiente para distinguir apariciones no acredita continuidad.

En el mismo ejemplo con cinco posiciones, EXP-01 asignaba racha 2 y peso 1/2. La corrección da racha 1 y peso 1/16 para el eje real, y conserva 2 y 1/2 en el elegible. Medias 81/17 y 11/3. Para calendario al día 6, edades 5 y 1, pesos 1/32 y 1/2. La configuración guarda eje, unidad, vida media, ancla y distancias. No se optimiza la vida media. Con la última inválida las edades del primer valor son 4 y 1. Las salidas se muestran en ejemplos.json y contraste_temporal.csv.

Las ampliaciones requieren autorización explícita, razón y correspondencia de muestra con instantánea. La validación de factores exige tiempo acreditado incluso si alguna fila queda fuera de la selección. El indicador de autorización representa una decisión del invocante, sin autenticar usuarios. El contrato SYN-SIGNED solo interviene en la prueba de media con signo (-1/2, ESS 2). No se añadió al catálogo. El registro de conteo negativo conserva su estado de origen y queda en I.

## Cobertura funcional
Se probaron todos los contratos en sus unidades, con dos valores válidos, un valor fuera de dominio y una ausencia. Los resultados funcionales cubren 172 pares. Se contrastaron además 2064 ejecuciones de variantes sobre 640 relaciones conceptuales distintas. No se ejecutaron aritméticamente las 4288 celdas. Para categorías e instantes se conserva orden estructural sin derivar una media ni una racha por umbral numérico. Los instantes sin homologación de reloj mantienen límites históricos del perfil. MP-06.02 se reclasifica de condicional a no aplicable para DIS-07 y TER-02 por coherencia con MP-08.03, pues solo admiten equipo. Esta interpretación de aparición individual se deja expresamente a auditoría. Se mantuvieron 4286 relaciones sin cambios.

## Regresión y discrepancias
Las suites anteriores se ejecutaron en copias. Las dos variantes de muestreo pasaron 40 PT, 10 EX y 15 MUT cada una con los oráculos históricos. Se conservó la asignación de los 12 FM dentro de esas pruebas. Se añadieron al arnés corregido posiciones explícitas para FM05, FM11 y perfiles, eje MATCH para la ventana esperada, orden cronológico en vez de léxico para el marco automático y justificación, autorización y fecha de factores en las expansiones. La primera ejecución corregida rechazó el orden léxico de PT09. La mutación histórica MUT15 mantuvo inicialmente la revisión en el nuevo hash de universo y sobrevivió. Para reproducir la omisión efectiva se eliminó del cálculo mutante también esa huella derivada. Ver incidencia_MUT15.csv y cambios.diff. No se cambió ninguna expectativa.

PC07 detectó inicialmente enteros de calendario serializados como cadenas. Se conservó PC_inicial.csv y se normalizaron solo los días exactos a entero. En MC05 la primera inyección terminó por la validación de no negatividad en el acumulador temporal. No se contabilizó como detección. Se separó la acumulación de escalares finitos, posterior a la validación del contrato, de la validación de pesos. En la repetición, el mutante incorporó la clave negativa en VS y se detectó por contenido. El verificador conserva los saltos de línea de Windows al reconstruir hashes de mutantes.

Las regresiones de MET-01.2, MET-01.3 y MET-01.3-EXP-02 corresponden a 205, 260 y 187 casos. Se ejecutó el mecanismo de regresión anterior con sus mediciones internas necesarias. Las diferencias de identidad global entre versiones son esperadas por la instantánea, el versionado y las nuevas coordenadas. El hash de los contrastes correctivos fue {load(X/'correctivo_A.json')['sha256']} en dos procesos distintos.

## Rendimiento y limitaciones
100 entidades, 30 filas por entidad, cinco ventanas LAST de 4 a 8 observaciones, recencia de una aparición y FULL. Tres repeticiones por versión después de calentamiento, procesos aislados y sucesivos en el mismo entorno. La huella de selección, media ponderada, ESS y media descriptiva coincidió en las seis. Medianas de {old:.6f} a {new:.6f} s ({(new/old-1)*100:+.2f} %). El incremento es compatible con la comprobación reiterada de la huella del universo, las validaciones y la construcción de coordenadas. No se aisló causalmente cada coste. No se repitieron las 48 mediciones de EXP-01 ni se estimó consumo de memoria. Este contraste no acredita un plazo operativo de 60 minutos. Sin extrapolación a datos reales.

## Reproducción
Desde la raíz del proyecto Windows con entradas originales en Descargas. Para comprobar el paquete extraído ejecutar con Python local aislado el archivo verificar.py desde su ubicación. Para reproducir íntegramente usar otra copia de trabajo sin EXP-02, con este paquete extraído en un directorio externo. Ejecutar preparar.py desde la raíz y copiar solo los scripts .py del paquete al nuevo directorio experimental una vez concluida la preparación. La congelación en reproducción verifica las referencias originales mediante el sello entregado. Ejecutar los pasos de reproducir.md. No ejecutar base4.py directamente.
"""
(X/'informe.md').write_text(report,encoding='utf8')
print('PASS',len(after),old,new,(new/old-1)*100)
