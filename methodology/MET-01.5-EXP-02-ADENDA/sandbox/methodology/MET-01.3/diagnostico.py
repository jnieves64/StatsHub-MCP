from entrada import *
names=['Cobertura','Concentración','Dispersión','Forma','Ceros','Exposición','Estabilidad','Dependencia','Sensibilidad','Heterogeneidad']
metrics=['válidas/solicitadas','masa en región','varianza muestral','media menos mediana','masa en cero','R90 acumulado','media final menos inicial','autocorrelación 1','media menos mediana tras winsorización del 10% de la media','diferencia de medias por subgrupo']
metrics[8]='media menos media winsorizada al 10%'
limits=['Depende del marco solicitado','Región fijada por el analista','Escala al cuadrado','No prueba asimetría','Sin modelo de referencia','HA-10 abierto','Sin prueba de ruptura','Sin prueba de independencia','No retira observaciones','Sin ajuste por composición']
def diagnose(rows,bounds=(0,1),axis='aparición'):
    x=validate(rows)
    out=[]
    vals=[BAD]*10 if x==BAD else [NA]*10
    if x!=BAD:
        vals[0]=coverage(rows)[6]
        if x and cat[rows[0]['id']]['naturaleza'] not in ('categoría','instante'):
            valid=[r for r in rows if r['estado'] in ('ZERO','OBSERVED')]
            t=[r['indice'] if axis=='aparición' else date.fromisoformat(r['fecha']).toordinal() for r in valid]
            n=len(x)
            vals[1:5]=[region(x,*bounds),var(x),avg(x)-med(x),region(x,0,0)]
            if rows[0]['id'] in cat and cat[rows[0]['id']]['naturaleza']=='conteo' and rows[0]['unidad']=='jugador-encuentro':
                rate=exposure([(r['valor'],r.get('minutos')) for r in valid])
                vals[5]=rate if isinstance(rate,str) else rate[3]
            if n>=2:
                state=valid_axis(x,t,axis)
                vals[6]=compare(x,(0,n//2),(n-n//2,n))[2] if state=='OK' else state
                vals[7]=temporal(x,t,1,axis)
            vals[8]=avg(x)-robust(x,F(1,10))[1]
            groups={r.get('grupo') for r in valid}
            if len(groups)==2 and None not in groups:
                a,b=[avg([r['valor'] for r in valid if r['grupo']==g]) for g in sorted(groups)]
                vals[9]=b-a
            else: vals[9]=UN
    for i,v in enumerate(vals):
        state=v if isinstance(v,str) else 'DESCRIPTIVE'
        out.append(dict(id=f'DG-{i+1:02}',dimension=names[i],indicador=metrics[i],muestra=[r.get('encuentro') for r in rows],
            validas=len(x) if x!=BAD else 0,resultado=v,interpretacion=metrics[i]+' en la muestra' if state=='DESCRIPTIVE' else 'Sin interpretación',
            limitacion=limits[i],version='1.0.0',fuente=sorted({r.get('fuente','') for r in rows}),estado=state,
            eje=axis,region=bounds,variable=rows[0].get('id') if rows else None))
    return out

