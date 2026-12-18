from plan import *
import perfiles as p,series as ts,operaciones as op,catalogo as cat,marco as m,nucleo as s
import math,types,copy
assert canon(frozen())==canon(load('plan_congelado.json'))
f=load('fixtures.json')
a,b,d=f['a'],f['b'],f['series']
ids=lambda n:list(map(str,range(n)))
opts=p.options
def profile(x,mode='FULL',**kw):
    return p.profile(p.fixture(x),ids(len(x)),mode=mode,params=kw.pop('params',opts(len(x))),**kw)
def record(pro,k):
    return p.results(pro)[k if k.startswith('DG') else 'ED-'+k]
def val(pro,k):return record(pro,k)['valor']
def status(pro,k):return record(pro,k)['estado']
def equal(x,y):
    if type(x)==float:return math.isfinite(y) and math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-12)
    if isinstance(x,list):return isinstance(y,list) and len(x)==len(y) and all(equal(i,j) for i,j in zip(x,y))
    if type(x) in (F,int):return type(y) in (F,int) and x==y
    return type(x)==type(y) and x==y
def case(i,k,y):
    ref=expect[i][k]
    return dict(grupo=group(i),caso=k,esperado=ref,obtenido=y,estado='PASS' if equal(ref,y) else 'FAIL')
def denied(rows,frame=2,k='OFF-01'):return p.profile(rows,frame,k)['estado']
def coverage(rows,frame):
    v=m.validate(rows,'OFF-01',frame)['conteos']
    return v[:4]+v[9]
def target(module,number):
    if number==11:return module.complete(list(cat.items)[:-1])
    if number==12:return module.ac(d,d,0)
    if number==13:return module.slope(f['B'],f['B'])
    if number==14:return len(module.results(module.profile(p.fixture(a),6,mode='FULL',params=opts(6))))
    if number==15:return module.validate(p.fixture([1]*14),'OFF-01',20)['conteos'][0]
    if number==16:return module.rule('DIS-04','ED-03.11')[0]
    if number==17:return module.streak([True,None,True])[0]
    if number==18:return [v[0] for v in module.prefix(d)]
    if number==19:return module.strata([[1,29],[1,30],[1,60]],opts(3)['estratos'])
    if number==20:return module.integral(profile(a,'CORE'),'FULL')
spec=[
(cat,'return set(keys)==set(items) and len(keys)==82','return True',31,'incompleto',False),
(ts,'k<0','k<=0',44,'cero',1),
(ts,'if len(x)<2:return NA','if len(x)<2 or len(set(b-a for a,b in zip(t,t[1:])))>1:return NA',45,'irregular B',1),
(p,'else:data[p]=record',"elif p!='ED-04.06':data[p]=record",48,'completo',82),
(m,'n=len(frame) if ids else frame','n=len(rows)',52,'FC02',20),
(cat,"key=='ED-03.11' and t!='conteo'","False",55,'dispersión proporción',N),
(ts,'current=last=0\n        elif','last=0\n        elif',37,'sin unión',1),
(ts,'total+=v','total+=x[-1]',41,'acumulada',[1,F(3,2),2,F(5,2),3]),
(op,'or t<hi','or t<=hi',40,'bordes',[[1,1,29,F(90,29)],[1,1,30,3],[1,1,60,F(3,2)]]),
(p,"return p.get('profile_id')==mode and {k for k,r in results(p).items() if r['estado']==V}==expected","return bool(p.get('procedimientos'))",-15,'integral',False)]
def mutate():
    out=[]
    for i,(module,before,after,g,k,ref) in enumerate(spec,11):
        source=Path(module.__file__).read_text(encoding='utf-8-sig')
        assert source.count(before)==1,(i,before)
        mutant=types.ModuleType('alterado')
        code=source.replace(before,after)
        exec(compile(code,'alterado','exec'),mutant.__dict__)
        ctrl=target(module,i)
        bad=target(mutant,i)
        out.append(dict(id=f'MUT-D{i}',prueba=group(g),caso=k,control=ctrl,esperado=ref,incorrecto=bad,cambio=[before,after],sha256=sha(code.encode()),detectada=equal(ref,ctrl) and not equal(ref,bad)))
    return out
def tests():
    checks=[]
    def check(i,*vals):
        assert len(vals)==len(expect[i]),(i,len(vals))
        checks.extend(case(i,k,y) for k,y in zip(expect[i],vals))
    full=profile(a)
    core=profile(a,'CORE')
    custom=profile(a,'CUSTOM',custom=['ED-03.11'])
    allresults=p.results(full)
    rows=p.fixture(a)
    check(31,[len(full['procedimientos']),len(full['diagnosticos']),len(cat.items)],len(set(cat.items)),cat.complete(list(cat.items)[:-1]))
    check(32,sum(v['estado']==V for v in allresults.values()),set(allresults)==set(cat.items),all(callable(v) for v in (op.calculate,p.diagnosis,m.validate,ts.slope,ts.ac)))
    check(33,[val(full,'03.0'+str(j)) for j in (1,2,3)],op.limits([9])[2],op.limits([]))
    check(34,val(profile(f['support']),'04.06'),status(profile([]),'04.06'))
    check(35,[val(full,k) for k in ('05.04','05.05')],status(profile(a,params={}), '05.04'),status(profile(a,params={'baja':[2,1]}),'05.04'))
    lines=val(full,'06.06')
    check(36,lines,all(x[0]>=y[0] and x[1]<=y[1] for x,y in zip(lines,lines[1:])),[sum(v[:3]) for v in lines],op.lines(a,[float('nan')]))
    check(37,ts.streak(f['seq']),target(ts,17),ts.streak([]))
    pairs=f['pairs']
    exp=p.profile([m.obs(i,v,minutos=t) for i,(v,t) in enumerate(pairs)],3,mode='FULL',params=opts(3))
    check(38,[val(exp,'07.01'),val(exp,'07.02'),val(exp,'07.03'),*val(exp,'07.04')],[val(exp,'07.05'),val(exp,'07.06')],op.rates([0,3],[{'minutos':0},{'minutos':60}],[])[6],op.rates([1],[{'minutos':-1}],[])[6])
    dist=val(exp,'07.09')
    check(39,dist['valores'],dist['mediana'],[val(exp,'07.07'),val(exp,'07.08')])
    bins=val(exp,'07.10')
    check(40,[v[3] for v in bins],[sum(v[i] for v in bins) for i in [1,2]],[v[0] for v in target(op,19)],op.strata(pairs,[[0,60],[30,None]]),op.strata(pairs,[[0,30]]))
    check(41,target(ts,18),ts.prefix([1,None,3]))
    alternative=val(profile(b),'09.04')
    check(42,[v['media'] for v in alternative],len(set(v['sample_id'] for v in alternative)),op.sensitivity(a,ids(6),0.1,['X'],'S'))
    check(43,op.context(True),op.context(False),*[op.context(True,{'tipo':k,'evidencia':'sintética'}) for k in ['CONTEXT_DOCUMENTED','DATA_ERROR_CONFIRMED']],op.context(True,{'tipo':'DATA_ERROR_CONFIRMED'}))
    check(44,ts.ac(d,d,0),ts.ac([1]*5,d,0),*[ts.ac(d,d,k) for k in (-1,0.5,5,1,2)])
    A,B=f['A'],f['B']
    check(45,*[ts.slope(x,t) for x,t in [(A,A),(A,[1,2,3]),(B,B),(A,[1,1,2]),(A,[0,1,float('inf')]),(A,A[::-1])]])
    check(46,[A[1]-A[0],'días',ts.ac(A,A,1,'calendario','días')],ts.ac(B,B,1,'calendario','días'),ts.windows(B,B,2)[0][1],ts.windows(B,B,2,'calendario')[0],ts.ac(B,B,1))
    check(47,p.integral(core,'CORE'),status(core,'05.01'),core['estado'])
    check(48,len(allresults),sum(v['estado']==V for v in allresults.values()),len({g for g,j,title in cat.items.values()}),status(profile(a,params={}), '02.04'))
    check(49,status(custom,'03.11'),status(custom,'09.02'),status(custom,'03.05'),cat.coverage<=set(custom['seleccion']),profile(a,'CUSTOM',custom=['FAKE'])['estado'])
    check(50,val(full,'02.01'),val(full,'02.02'),val(full,'03.05'),val(full,'04.05')[0],val(full,'05.01')[0],val(full,'05.02')[1],val(profile(b),'02.06'),
        [val(full,k) for k in ['02.01','02.02','03.05','03.10','03.11']]==[s.avg(a),s.med(a),s.var(a),s.mad(a),s.dispersion(a)],val(profile([0,1,2,3,8]),'04.05')[2])
    r14=p.fixture(list(range(14)))
    r18=r14+[m.obs(14,None),m.obs(15,None,estado=I),m.obs(16,None,estado=N),m.obs(17,None,estado=N)]
    cov=m.validate(r18,'OFF-01',ids(20))
    sets=list(map(set,cov['conjuntos']))
    check(51,coverage(r18,ids(20)),sets[2]<=sets[1]<=sets[0]<=set(ids(20)),cov['conteos'][6],cov['conteos'][4])
    check(52,coverage(r14,20),coverage([],20),coverage([],0))
    check(53,coverage(r14,None),coverage(r14,None)[4])
    r=m.obs(0,2)
    check(54,denied([r,r]),denied([r],['X']),denied([r,m.obs(1,2,version='2')]),denied([r,m.obs(1,2,modalidad='ajustada')]),denied(rows,2),denied([r],['0','0']),denied([r],1,'X'),len(m.validate(p.fixture([2,2]),'OFF-01',2)['conjuntos'][2]),val(profile([3,None]),'02.01'),val(p.profile([m.obs(0,0.5,'DIS-04')],1,'DIS-04'),'02.01'),denied([m.obs(0,float('inf'),'OFF-11')],1,'OFF-11'))
    mat=cat.matrix()
    check(55,sum(r['elemento'].startswith('ED') for r in mat),sum(r['elemento'].startswith('DG') for r in mat),len({(v['variable'],v['elemento']) for v in mat}),all(v['condiciones'] and v['justificacion'] for v in mat),len(set(v['dominio'] for v in mat)),target(cat,16),cat.rule('EXP-04','ED-02.01')[0],cat.rule('EXP-06','ED-02.01')[0])
    def effective(k,v,z):return status(p.profile([m.obs(0,v,k)],1,k,'FULL',params=opts(1)),z)
    check(56,status(full,'03.11'),effective('DIS-04',0.5,'03.11'),effective('EXP-01',15,'02.01'),effective('EXP-02',1,'02.01'),effective('EXP-04','ala','02.03'),effective('EXP-06',{'periodo':'H1','reloj':'local','minuto':2},'02.01'),effective('OFF-11',1.5,'02.01'),status(profile(a,params={}),'02.04'),status(profile(a,params={'pesos':[-1]*6}),'02.04'),status(profile([2]*5),'09.02'))
    check(57,all(k in full for k in 'profile_id sample_id variable_id modalidad version cobertura procedimientos diagnosticos limitaciones procedencia'.split()),all({'parametros','denominador','unidad','version','sample_id'}<=r.keys() for r in allresults.values()),'sintética' in full['procedencia'])
    dg=full['diagnosticos']
    check(58,len(dg),all(r['estado_diagnostico']=='DESCRIPTIVE' for r in dg.values()),all(not {'prediccion','probabilidad','score'}.intersection(r) for r in dg.values()),status(p.profile([m.obs(i,v) for i,v in enumerate(a)],6,mode='FULL',params=opts(6)),'DG-10'))
    before=sha(canon(rows))
    p.profile(rows,6,mode='FULL',params=opts(6))
    check(59,sha(canon(rows))==before,alternative[0]['n']==10 and alternative[-1]['n']==9 and b==load('fixtures.json')['b'])
    oracle=load('auditoria_algebraica.json')
    check(-9,len(oracle),all(r['estado']=='PASS' for r in oracle))
    check(-10,all(record(full,k[3:])==record(core,k[3:]) for k in cat.core),all(record(full,k[3:])==record(custom,k[3:]) for k in custom['seleccion']),val(full,'02.01')==val(profile(a[::-1]),'02.01'))
    future=d+[100]
    check(-11,ts.prefix(d)==ts.prefix(future)[:-1],ts.windows(d,d,3)[0]==ts.windows(future,d+[6],3)[0][:-1],ts.windows(B,B,2,'calendario')[0]==ts.windows(B+[100],B+[7],2,'calendario')[0][:-1])
    mutations=mutate()
    check(-12,*[r['detectada'] for r in mutations])
    return dict(casos=checks,mutaciones=mutations,perfiles=[full,core,custom,exp])
if __name__=='__main__':
    start=time.time()
    result=tests()
    save(sys.argv[1]+'.json',result)
    save(sys.argv[1]+'_meta.json',dict(pid=os.getpid(),inicio=start,duracion=time.time()-start,python=sys.version))
    print(len(result['casos']),[r for r in result['casos'] if r['estado']!='PASS'])

