# MET-01.10-RF — Dictamen independiente e instrucción correctiva focalizada
**v1.0.0 | 18/12/2026 | Lead Sharp Analyst Football**
Dictamen auditoría: PARTIAL. Instrucción propuesta, autorización de José Nieves mediante aprobación y remisión a Codex. EXP-01 conserva su PASS experimental; MET-01.10 no se eleva a N3. No iniciar .11.

## 1. Evidencia de auditoría independiente
Se extrajo el ZIP y se compararon sus bytes, manifiesto y acta. Se ejecutaron en dos rondas Python independientes los instrumentos ensayar_v3.py, integracion.py y detectar.py: las proyecciones decodificadas coincidieron íntegramente con proceso_A.json y proceso_B.json, incluido el resultado de cada caso y mutante. demo/demo_MD.py produjo JSON semánticamente idéntico a demo_salida.json (no se reclama identidad byte a byte entre plataformas). Se ejecutó verificar.py y se comprobó externamente la referencia .9-RF. Las cinco discrepancias literales por alias mutable se preservan; sus cinco sucesores y los restantes controles añadidos satisfacen sus expectativas. Esta incidencia instrumental no justifica repetir la campaña ni es un hallazgo funcional nuevo.

| Control | Resultado |
|---|---|
| ZIP SHA-256, 1.134.421 bytes, CRC, 82 miembros | PASS |
| Manifiesto | 81/81 |
| Acta externa correlacionada con ZIP/manifiesto/proyección | PASS |
| Especificación y cuatro conclusiones aprobadas | 5/5 idénticas |
| Módulos/entradas demo comunes con RF .9 | 31/31 idénticos |
| Catálogo y reglas RIM | 2/2 huellas esperadas |
| Casos originales y sucesores reproducidos | 65/65 resultados reproducidos, 60 conformes y 5 discrepancias instrumentales preservadas |
| Integraciones | 14/14 |
| Mutaciones | 4/4 |
| Contratos | 64 matrices, 49 colectivos y 48 individuales condicionales |
| Demostración portátil | PASS semántico |
| Inventario protegido | 2.643 coincidencias documentales, no acceso al árbol Windows |
| Antecedentes | 722 conservados documentalmente |

ZIP SHA-256: c40ca73dfe601ef64ba3dc352701d4a16625077f94464f848e473b28c55421f5
Acta SHA-256: a00e4b7d16b3e4fdd05afccd02535b79b55c00414dffab2efdf5bf0b590c9d42
Manifiesto: 933262da20bdc2d3be7a631a722465b4534dec41db6fc7afc67f0fd8575ef7a4
Huella del archivo proceso_A.json: a113ee94d53e96cd805891a0211d60fe4689d31394085fa0ba0cdbd56aa68bb8

## 2. Hallazgos y criterios
Los seis adversarios que siguen se ejecutaron realmente sobre demo/dependencia.py extraído del ZIP. Todos son variaciones pequeñas de los fixtures existentes; no invalidan los resultados matemáticos positivos.
- RF-MD01 (alta), restricción de suma fija ignorada por MD-01: dos marginales degeneradas en 1 con fixed_sum=0 producen AND=OR=condicional=1 y EMIT. No existe ninguna ley conjunta compatible (suma=2). scope valida el tipo de fixed_sum pero la rama MD-01 no valida su factibilidad.
- RF-MD02 (alta), acreditación contextual inconsistente: relation con game explícitamente ajeno; sample con game/league ajenos; policy con game ajeno y acreditación temporal explícita. Tres rutas admiten contradicciones y emiten. No se exige introducir nuevos campos para todas las acreditaciones sintéticas existentes: los campos de contexto opcionales que sí declaran deben ser compatibles. La identidad del par ya se acredita en relation.x/y.
- RF-MD03 (alta), cotejo de estimandos omitido: MD-02 require_equal compara leyes con marginales collective mientras relation.estimands es conditional; MD-04 require_equal compara la hija derivada collective con una ley externa conditional. Ambas emiten. Una igualdad matemática no acredita equivalencia contractual.

| Criterio | Auditoría |
|---|---|
| CA-MD01 | FAIL: RF-MD02 |
| CA-MD02 | FAIL: RF-MD01 |
| CA-MD03 | PARTIAL: RF-MD02/03; fórmulas positivas reproducidas |
| CA-MD04 | PARTIAL: RF-MD03; jerarquía y precisión probadas conservadas |
| CA-MD05 | PASS en alcance reproducido |
| CA-MD06 | PASS en alcance reproducido, salvedades de inventario/congelación documental |

No se certifica precisión universal, independencia real, datos reales, rendimiento operativo, validez empírica/predictiva/comercial/productiva ni integridad física de todo Windows. No se reconstruyen los módulos previos.

## 3. Insumos y límites de ejecución
Usar únicamente la especificación unificada .10 v1.0.0, este documento, el ZIP y acta EXP-01 entregados con las huellas anteriores. El ZIP contiene las conclusiones y dependencias necesarias: verificar CRC, manifiesto, acta, archivos y sellos, y reutilizar. Verificar referencias .9-RF locales cuando sean necesarias para el cotejo de originales; no descargar fuentes, datos reales ni consultar StatsHub. Usar copia aislada methodology/MET-01.10-RF/; modificar solo dependencia.py en la copia, instrumentos y demo si estrictamente requerido. Preservar EXP-01 y anteriores, sus oráculos, salvedades y resultados. Sin nueva arquitectura, sin nuevos modelos ni nuevas normas. No iniciar .11.

## 4. Correcciones autorizadas
**R01, factibilidad estructural MD-01:** antes de EMIT o presentar compatibilidad certificada, validar restricciones fijas. Para fixed_sum=c y conteos no negativos, si alguna marginal tiene soporte incompatible o medias suman distinto de c, INVALID. En soporte finito comprobar equivalencia de masa de X=k con Y=c-k, respetando adicionalmente identidad/subconjunto y límites (si ambos activos). Una diferencia probada INVALID, imposibilidad de certificación INCOMPLETE/ABSTAIN; no confundir límites de identificación con evidencia de ley compatible. En caso compatible conservar consultas válidas; no debe inventar precisión ni independencia. Reusar operadores de soporte y masa existentes. No requiere modelo nuevo.

**R02, acreditaciones contextuales:** reutilizar una barrera común para relación, muestra y política activa (incluidas sus acreditaciones explícitas de par). Validar las contradicciones de identidad, contexto, contrato, unidad, periodo y fecha declaradas antes de consumir. Mantener los fixtures sintéticos mínimos válidos que no declaren campos opcionales. La fecha futura inequívoca es INCOMPLETE, malformada INVALID; no afectar ramas marginales independientes. No confundir identidad de la muestra/objetivo con identidad de sus filas históricas. No exigir que una fila histórica corresponda al encuentro objetivo. No convertir ABSTAIN en EMIT.

**R03, estimandos en igualdad externa:** para cada marginal externa activa cuyo cotejo de ley sea requerido en MD-02/MD-04 validar identidad y estimando de su lado antes de igualar masa/parámetros. Contradicción INVALID, ausencia activa INCOMPLETE. No mezclar condicionados, incondicionales ni escenarios. Mantener las marginales separadas cuando igualdad no exigida. Preservar los resultados positivos compatibles y la salida marginal cruda.

## 5. Contraejemplos obligatorios reproducibles
Extraer EXP-01; ejecutar con Python estándar desde directorio de extracción. El siguiente código describe de forma exacta las entradas adversarias; las salidas esperadas se congelan antes de modificar la copia. Todos deben dar INVALID y ABSTAIN en el candidato y las consultas dependientes, con valor nulo. Conservar las marginales independientes. En la última prueba el estimando externo es incorrecto aunque la ley matemática coincide.

```python
import json, copy, sys
sys.path.insert(0, 'demo')
from dependencia import evaluate_dependency
cases = json.load(open('casos.json', encoding='utf-8'))
cases.update(json.load(open('casos_adicionales.json', encoding='utf-8')))
def load(k):
    return copy.deepcopy(cases[k]['input'])
tests = {}
d = load('FD-01.one')
d['relation']['fixed_sum'] = 0
tests['RF-MD01.1'] = d
# Antes: 1,1,1 EMIT; suma real 2.
d = load('FD-06.product')
d['relation']['game'] = 'OTHER'
tests['RF-MD02.1'] = d
# Antes: 3/8,7/8,3/4 EMIT.
d = load('FD-03.empirical')
d['candidate']['sample'].update(game='OTHER', league='OTHER')
tests['RF-MD02.2'] = d
# Antes: 1/2,3/4,1 EMIT.
d = load('FD-06.product')
d['policy'].update(game='OTHER', available=d['pair']['x']['available'],
                   source='synthetic', revision=1)
tests['RF-MD02.3'] = d
# Antes: 3/8,7/8,3/4 EMIT.
d = load('boundary.FD10.equal_external')
d['relation']['estimands'] = ['conditional','conditional']
tests['RF-MD03.1'] = d
# Antes: 1/2,3/4,1 EMIT; ambas fuentes collective.
d = load('FD-08.binomial')
s = copy.deepcopy(d['sources']['x'])
s['input']['objective'] = copy.deepcopy(d['pair']['y'])
s['input']['source'].update(value=1, estimand='conditional')
s['input']['candidate'].update(p='1/4')
d['sources']['y'] = s
d['candidate']['require_equal'] = True
tests['RF-MD03.2'] = d
# Antes: PMF 3/16 EMIT; hija externa conditional.
for k, d in tests.items():
    r = evaluate_dependency(**d)
    print(k, r['state'], r['decision'],
          [(q['state'], q.get('value'), q['decision']) for q in r['queries']])
```

Controles positivos y fronteras mínimos: (a) RF-MD01.1 cambiando fixed_sum=2 mantiene 1,1,1; soporte finito con medias compatibles pero masas reflejadas incompatibles INVALID (X degenerado 1, Y 0/2 equiprobable, suma fija 2); X,Y Poisson no degeneradas con suma fija finita, INVALID por soporte. (b) revertir cada contradicción contextual y reproducir valores anteriores, probar un contexto explícito correcto; registrar disponibilidad futura y malformada de muestra/política, con estados definidos. (c) restituir collective en RF-MD03.1; en RF-MD03.2 usar estimand='collective': 3/16 y 143/256, 175/256, 143/175 y cero fuera de soporte. Verificar diferencia de ley real y ausencia activa siguen rechazadas. Probar direct/facade/cache y preservación de marginales ante cada área. No sumar casos por combinatoria.

## 6. Regresiones y aceptación
1. Verificar fuentes e integridad; congelar los seis adversarios, controles y expectativas y reproducir en original aislado antes de edición. Conservar comparador, sello, registros crudos.
2. Corregir R01-R03; pruebas focalizadas. Tres mutaciones nuevas (una por área): ignorar factibilidad de fixed_sum, desactivar la barrera contextual de una ruta afectada, omitir estimando al cotejar ley. Detectarlas con adversarios específicos. Reutilizar los cuatro detectores históricos si siguen afectados; registrar el cambio del punto de inyección si fuera indispensable sin cambiar el riesgo.
3. Ejecutar una vez los 65 casos históricos recientes y los 14 controles de integración por su bajo coste directo y cambio transversal; conservar la distinción de cinco fixtures originales defectuosos (60 resultados conformes, cinco discrepancias explicadas ya acreditadas y sus sucesores satisfactorios). Ningún resultado de un caso válido puede degradarse sin justificación contractual explícita; no reescribir oráculos. No ejecutar 722 campañas ni benchmarks.
4. Mantener demo portátil real (padre contextual 18, hijo 6, PMF 72e^-18), las 64 clasificaciones y cuatro capacidades. Dos procesos con misma proyección semántica completa. Inventarios y exclusiones antes/después, sin atribuir acceso no ejercido.
5. Cinco criterios: CA-RF01 reproducción previa y fuentes; CA-RF02 seis adversarios y controles positivos con estados esperados; CA-RF03 regresiones, mutaciones y demo; CA-RF04 API/fachada/caché y reproducibilidad; CA-RF05 preservación, manifiesto y acta externa. PASS integral solo 5/5. Salvedades reales explícitas.

Autonomía para reparar incidencias instrumentales preservando intentos y expectativas; detener solo ante insumo indispensable, cambio normativo o riesgo material fuera del alcance. Entregar una sola vez MET-01.10-RF_evidencias_auditoria.zip, acta_verificacion_MET-01.10-RF.json externa y demo funcional. Incluir informe breve, código, fixtures/oráculos/sellos, resultados iniciales y finales, pruebas/detectores y diffs, proyección de ambos procesos, inventario, manifiesto y verificador. Sin duplicar paquetes históricos. No transferir automáticamente. Detener hasta auditoría de cierre y aprobación expresa. No iniciar .11.
