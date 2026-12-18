from util import *
N='NOT_APPLICABLE'
I='INVALID'
U='UNVERIFIED'
C='INCOMPATIBLE'
L='INCOMPLETE'
V='VALID'
R='NOT_REQUESTED'
expect={
31:{'inventario':[72,10,82],'únicos':82,'incompleto':False},
32:{'ejecución real':82,'sin pendientes':True,'funciones':True},
33:{'límites':[0,5,5],'unitaria':0,'vacía':N},
34:{'soporte':[0,2,5],'vacío':N},
35:{'regiones':[F(1,2),F(1,3)],'sin parámetros':L,'invertida':I},
36:{'cinco operadores':[[5,0,1,6,1],[3,3,0,3,3],[2,3,1,3,4]],'monotonía':True,'partición':[6]*3,'no finita':I},
37:{'secuencia':[3,2,1],'sin unión':1,'vacía':[0,0,0]},
38:{'minutos':[150,50,45,75,950,1425],'producción':[9,3],'nula':U,'negativa':I},
39:{'intensidades':[4,6,12],'mediana':6,'tasas':[F(27,5),F(22,3)]},
40:{'estratos':[12,6,4],'recomposición':[9,150],'bordes':[1,1,1],'solapamiento':I,'sin asignar':L},
41:{'acumulada':[1,F(3,2),2,F(5,2),3],'desconocido':[[1,1,1],[1,1,F(1,2)],[2,2,F(2,3)]]},
42:{'alternativas':[F(47,10),F(13,4),F(33,10),3],'identidades':4,'exclusión ajena':I},
43:{'bandera':'STATISTICAL_FLAG','sin contexto':'CONTEXT_UNVERIFIED','documentado':'CONTEXT_DOCUMENTED','confirmado':'DATA_ERROR_CONFIRMED','sin evidencia':U},
44:{'cero':1,'constante':N,'negativo':I,'fraccionario':I,'límite':I,'lag1':F(2,5),'lag2':F(-1,10)},
45:{'calendario A':1,'aparición A':2,'irregular B':1,'tiempo repetido':I,'tiempo no finito':I,'desorden':I},
46:{'paso':[2,'días',0],'irregular':N,'hueco':L,'ventana calendario':[1,2,6],'índice irregular':L},
47:{'fundamentales':True,'omisión visible':R,'estado':V},
48:{'completo':82,'válidos':82,'familias':10,'incompleto':L},
49:{'selección':V,'no pedido':R,'dependencia':V,'cobertura':True,'desconocido':I},
50:{'media':2,'mediana':F(3,2),'varianza':F(16,5),'p50':1,'g1':9*(6**0.5)/32,'g2':F(-21,32),'winsor':F(33,10),'directo':True,'HF8':F(14,3)},
51:{'FC01':[20,18,16,14,F(9,10),F(7,8),F(7,10)],'anidado':True,'ausentes':2,'ceros':1},
52:{'FC02':[20,14,14,14,F(7,10),1,F(7,10)],'FC03':[20,0,0,0,0,N,0],'FC04':[0,0,0,0,N,N,N]},
53:{'FC05':[None,14,14,14,U,1,U],'sin reconstrucción':U},
54:{'duplicado':I,'ajena':C,'versión':C,'modalidad':C,'exceso':I,'identidad repetida':I,'variable desconocida':I,'iguales':2,'sin imputar':3,'proporción':F(1,2),'infinito':I},
55:{'descriptiva':4608,'diagnóstico':640,'relaciones':5248,'justificadas':True,'dominios':7,'dispersión proporción':N,'nominal':N,'instante':U},
56:{'conteo':V,'proporción':N,'duración':V,'binario':V,'nominal':V,'instante':U,'modelo':V,'pesos faltantes':L,'pesos negativos':I,'constante':N},
57:{'metadatos':True,'resultados':True,'procedencia':True},
58:{'dimensiones':10,'estados':True,'sin predicción':True,'sin grupos':U},
59:{'original':True,'alternativa':True},
60:{'procesos':True,'hash':True},
-9:{'álgebra':21,'conforme':True},
-10:{'core full':True,'custom full':True,'permutación':True},
-11:{'prefijo':True,'ventanas':True,'calendario':True},
-12:{f'MUT-D{i}':True for i in range(11,21)},
-13:{'anteriores':260,'hash':'9b5c2747592417eb5132b116a4b9cf1a23b85ec5c53b50c4b890cd1ee85c1b87','mutaciones':10,'sin diferencias':True,'reutilización':True},
-14:{'anteriores':205,'hash':'548b0665208369f3ff830241a4df9779fde011f4e16afb78ac28e1c34b64177d','conforme':True},
-15:{**{f'RC-F{i:02}.{profile}.{j}':n for i,(n,m) in enumerate(load('fixtures.json')['scenarios'],1) for profile in ('CORE','FULL') for j in (1,2,3)},'observaciones':3762000,'perfiles':45600,'integral':True},
-16:{'integridad':True,'restricciones':True,'independencia':True}}
def group(i):return f'PT-D{i}' if i>0 else f'EX-D{-i:02}'
def frozen():
    return dict(casos=[[group(i),k,v] for i,d in expect.items() for k,v in d.items()],archivos={p:sha(Path(p).read_bytes()) for p in ['protocolo.md','criterios_aceptacion.md','plan.py','fixtures.json','oraculo.py','auditoria_algebraica.json']})
if __name__=='__main__':
    assert not Path('plan_congelado.json').exists()
    save('plan_congelado.json',frozen())
    print(len(frozen()['casos']))

