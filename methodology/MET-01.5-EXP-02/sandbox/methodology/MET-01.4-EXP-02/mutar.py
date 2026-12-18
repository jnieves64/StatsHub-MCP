from ensayo import *
import ast
edits=[
 ('not end<cutoff','not end<=cutoff'),
 ('av and av>limit','False'),
 ("out['sample_id']=hid(out)","sets['D']=D+[k for k,v in data.items() for _ in v['source'][1:]]\n out['sample_id']=hid(out)"),
 ("require(all((v|dict(source=None))==(r|dict(source=None)) for v in candidates))","pass"),
 ("match=logic('AND',[f1,opt])","match=logic('OR',[f1,opt])"),
 ("require(values and all","values=[N if x==U else x for x in values]\n require(values and all"),
 ("'LAST':E","'LAST':D"),
 ("'LAST':E","'LAST':[i for i in E if data[i]['state']!='ABSENT']"),
 ("R=u['frame'];D=list(data)","R=u['frame'] if u['frame'] is not None else list(data);D=list(data)"),
 ("st=r['state'];v=r['value']","if r['state']=='ABSENT':r.update(value=0,state='ZERO')\n  st=r['state'];v=r['value']"),
 ("exp=[num(x)/h for x in ages]","exp=[num(x)/h for x in ages[::-1]]"),
 ("ess=1/sum(i*i for i in p)","ess=F(len(p))"),
 ("ids=comp['VS'][1]","ids=comp['VS'][1]+comp['VS'][0]"),
 ("hits=hits+1 if state=='HIT' else 0","hits=hits+1 if state=='HIT' else hits if state==U else 0"),
 ("out['sample_id']=hid(out)","out['sample_id']=hid(out|dict(universe_id=None,selected={k:v|dict(rev=None,order=None) for k,v in selected.items()}))")]
def prefix(pt):
 tree=ast.parse((X/'ensayo.py').read_text(encoding='utf8'))
 func=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='suite')
 found=0
 for j,node in enumerate(func.body):
  if isinstance(node,ast.For) and 'tests.append' in ast.unparse(node):found+=2
  if isinstance(node,ast.Expr) and ast.unparse(node).startswith('tests.append'):found+=1
  if found>=pt:break
 func.body=func.body[:j+1]+ast.parse('return tests['+str(pt-1)+']').body
 ns=globals().copy();exec(compile(ast.fix_missing_locations(ast.Module(body=[func],type_ignores=[])),'aislado','exec'),ns)
 return ns['suite']
import motor4
code=(X/'motor4.py').read_text(encoding='utf8')
rows=[]
for i,((a,b),pt) in enumerate(zip(edits,oracle['MUT'],strict=True),1):
 assert code.count(a)==1,a
 f=prefix(pt)
 orig=f(motor4)
 assert matches(orig,oracle['PT'][pt-1]),(pt,orig)
 mutant=ModuleType('aislado')
 exec(compile(code.replace(a,b),'aislado','exec'),mutant.__dict__)
 got=f(mutant)
 assert matches(orig,f(motor4))
 try:assert matches(got,oracle['PT'][pt-1])
 except AssertionError:state='PASS'
 else:state='FAIL'
 rows.append(dict(id=f'MUT-M{i:02}',prueba=f'PT-M{pt:02}',base=canon(orig).decode(),obtenido=canon(got).decode(),original=a,cambio=b,estado=state))
 print(i,pt,state)
table(X/'resultados_MUT.csv',rows)
