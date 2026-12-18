"""Quantitative tactical descriptors and synthetic contextual candidates."""
from copy import deepcopy
from fractions import Fraction as F
import json,math
import probabilistico as mp
rf=mp.rf
m=rf.m
B,I,N=mp.BAD,mp.INC,mp.NA
STAT=(B,I,N)
KIND={k:c['naturaleza'] for k,c in rf.cat.items()}
DESCRIPTORS={'T01':('DIS-07',None,1,False),'T02':('DIS-02','DIS-01',1,True),'T03':('OFF-01','DIS-01',100,False),'T04':('OFF-05','OFF-01',1,True),'T05':('DEF-09','DEF-07',1,True)}
need=mp.need
Reject=mp.Rejection
num=mp.num
def nonneg(x):return mp.nonnegative(x)
def status(err):
 s=str(err);return s if s in STAT else B
def result(value,decision='ABSTAIN',**details):
 if isinstance(value,str) and value in STAT:return dict(state=value,value=None,decision='ABSTAIN',cause=value,**details)
 return dict(state='ZERO' if value==0 else 'OBSERVED',value=value,decision=decision,cause='synthetic evidence',**details)
def safe(fn,*args):
 try:return fn(*args)
 except (Reject,ValueError,TypeError,KeyError,ArithmeticError,AttributeError,IndexError,StopIteration) as e:return result(status(e))
def seal(out,inputs):
 data=mp.mi.clean(out|dict(config_id=mp.uid(inputs),version='1.0.0',nature='synthetic tactical context'))
 data['materialization_id']=mp.uid(data);return data
def declared_decision(q):
 if 'state' in q:
  st=q['state'];need(st in ('OBSERVED','ZERO'),st if st in STAT else B)
 dec=q.get('decision','EMIT')
 need(dec in ('EMIT','ABSTAIN'))
 return dec
def decision(o,policy,active=()):
 if policy is not None:
  need(isinstance(policy,dict) and type(policy.get('synthetic')) is bool)
  pd=declared_decision(policy)
 else:pd='ABSTAIN'
 need(all(a in ('EMIT','ABSTAIN') for a in active))
 return 'EMIT' if policy and policy['synthetic'] and pd=='EMIT' and o['asof']=='AS_KNOWN' and all(a=='EMIT' for a in active) else 'ABSTAIN'
def dated(q,o):
 need(q is not None,I);need(isinstance(q,dict));mp.check_available(q,o)
 need(q.get('source') and q.get('revision') is not None,I)
 need(type(q['revision']) in (str,int) and bool(q['revision']))
def scope_fields(q,expected):
 # Compare only declared fields against the semantic object of the proof.
 # A proof's own id/revision/date are independent of the record's.
 need(isinstance(q,dict))
 for k,v in expected.items():
  if k not in q:continue
  choices=v if isinstance(v,tuple) else (v,)
  if k in ('start','cut','end'):
   need(any(x is not None and m.utc(q[k])==m.utc(x) for x in choices))
  else:need(q[k] in choices)
def accreditation(q,o,expected,active=True):
 if active:dated(q,o)
 elif q is None:return None
 else:need(isinstance(q,dict))
 scope_fields(q,expected)
 if not active:return None
 return declared_decision(q)
def objective_scope(o):
 return {k:o.get(k) for k in mp.KEYS}|dict(contract_version=o['contract'],objective_var=o['var'],objective_unit=o['unit'])
def historical_scope(team,o,r):
 c=rf.cat[r['var']]
 scope={k:r[k] for k in ('season','league','period','mode','contract','end') if k in r}
 scope.update(team=team,producer=team,game=r['id'],match_id=r['id'],encounter_id=r['id'],var=r['var'],contract_version=r['contract'],unit='TEAM_MATCH',observation_unit='TEAM_MATCH',stat=c['unidad'],scale=(c['unidad'],'equipo-encuentro'),conv=r['conv'],convention=r['conv'],row_revision=r['revision'],record_revision=r['revision'],player=None)
 for k in ('rival','start','cut','home'):
  if k in r:scope[k]=r[k]
 return scope
def select(team,o,var,s):
 need(isinstance(s,dict),I)
 mp.check_available(s,o)
 frame=s.get('frame');rows=s.get('rows')
 need(isinstance(frame,list) and isinstance(rows,list),I)
 need(all(isinstance(k,str) and k for k in frame) and len(frame)==len(set(frame)) and o['game'] not in frame)
 conv=s.get('convention');need(conv,I)
 scope_fields(s,dict(team=team,producer=team,var=var,period=o['period'],mode=o['mode'],league=o['league'],season=o['season'],unit='TEAM_MATCH',contract=rf.cat[var]['version'],contract_version=rf.cat[var]['version']))
 pool={};future=[];data=[]
 for r in rows:
  need(isinstance(r,dict))
  # Exclude unequivocal future records before value, weight or revision fields.
  if r.get('available') and mp.mi.when(r['available'],o['cut'])==I:
   future.append(r.get('id'));continue
  if r.get('end') and m.utc(r['end'])>=m.utc(o['cut']):
   future.append(r.get('id'));continue
  dated(r,o);need(r.get('end') and r.get('meta_time'),I)
  need(m.utc(r['end'])<=m.utc(r['available']))
  need(m.utc(r['meta_time'])<=m.utc(o['cut']),I)
  for k,v in dict(producer=team,var=var,season=o['season'],league=o['league'],contract=rf.cat[var]['version'],unit='TEAM_MATCH',period=o['period'],mode=o['mode'],stat=rf.cat[var]['unidad'],conv=conv).items():
   need(r.get(k) is not None,I);need(r[k]==v)
  need(r.get('id') in frame and r['id']!=o['game'])
  need(type(r['revision']) is int and r['revision']>=1)
  key=(r['id'],r['revision']);need(key not in pool or pool[key]==r)
  if key in pool:continue
  pool[key]=r
  scope_fields(r,historical_scope(team,o,r))
  need(r.get('f1') in ('MATCH','NO_MATCH','UNKNOWN'))
  need(r.get('weight') is not None,I);w=nonneg(r['weight'])
  if w:
   v=r.get('value');st=r.get('state')
   need(r.get('decision','EMIT') in ('EMIT','ABSTAIN'))
   need(st!=B)
   if st in ('OBSERVED','ZERO'):
    need(type(v) in (int,float) and not isinstance(v,bool) and m.value_ok(KIND[var],v) and (v==0)==(st=='ZERO'))
   else:need(st in ('NULL','ABSENT',N,B) and v is None)
  else:
   # Selection sees an absent value, never an imputed zero. Preserve the
   # original row in pool and validate declared historical identities.
   v=None;st='ABSENT'
  data.append(m.obs(r['id'],v,r['end'],entity=team,var=var,unit='TEAM_MATCH',period=o['period'],mode=o['mode'],contract=r['contract'],avail=r['available'],rev=str(r['revision']),order=r['revision'],source=r['source'],state=st,f1=r['f1'],meta={'weight':[r['weight'],r['meta_time']]}))
 if not data:return dict(state=I,valid={},selected={},frame=frame,future=future,coverage={'requested':len(frame),'selected':0},issues=['no admissible observations'],convention=conv)
 # Reuse canonical selection and weighting. Frame time and weights are actual supplied metadata.
 cfg=m.cfg(entity=team,var=var,unit='TEAM_MATCH',period=o['period'],mode=o['mode'],contract=rf.cat[var]['version'],cut=o['cut'],asof=o['asof'],frame_time=s['available'],start=min(r['end'] for r in data),axis='MATCH',objective='CT:'+o['game']+':'+team+':'+var)
 if o['asof']=='RETROSPECTIVE':cfg['extract']=o['cut']
 u=m.universe(data,frame,cfg)
 weights={k:r['meta']['weight'] for k,r in u['data'].items()}
 cfg.update(weight='generic',factors=[weights],factor_time=max(r['meta_time'] for r in pool.values()))
 material=m.sample(u,cfg)
 selected={k:pool[k,int(r['rev'])] for k,r in u['data'].items()}
 valid={k:selected[k] for k in material['sets']['VS'] if nonneg(selected[k]['weight'])}
 inactive={k:selected[k] for k in material['sets']['S']+material['sets']['Q'] if not nonneg(selected[k]['weight'])}
 missing=[k for k in frame if k not in selected and k not in future]
 unknown=[k for k in material['sets']['Q']+[k for k in material['sets']['S'] if k not in valid] if k not in inactive]
 state=I if missing or unknown or not (valid or inactive) else 'OBSERVED' if valid else N
 sample_dec=declared_decision(s) if valid else 'ABSTAIN'
 return dict(state=state,decision=sample_dec,valid=valid,inactive=inactive,selected=selected,frame=frame,future=future,coverage=material['coverage'],sets=material['sets'],sample_id=material['sample_id'],config_id=material['config_id'],convention=conv,issues={'missing':missing,'unknown':unknown})
def descriptor(team,o,samples,code,policy):
 n,d,mult,component=DESCRIPTORS[code]
 a=select(team,o,n,samples.get(n));b=select(team,o,d,samples.get(d)) if d else None
 if a['state']==I or b and b['state']==I:return result(I,samples=[a,b] if b else [a])
 rows=a['valid']|a.get('inactive',{});paired=[];inactive=[];wts=[];xs=[];ys=[];decisions=[a['decision']] if a['valid'] else []
 if b:
  need(a['convention']==b['convention'])
  other=b['valid']|b.get('inactive',{})
  if b['valid']:decisions.append(b['decision'])
  need(set(rows)==set(other),I)
  if component:
   rel=samples.get('relations',{}).get(n+'/'+d)
   scope=dict(team=team,producer=team,unit='TEAM_MATCH',observation_unit='TEAM_MATCH',var=(n,d),numerator=n,denominator=d,contract=(rf.cat[n]['version'],rf.cat[d]['version']),numerator_contract=rf.cat[n]['version'],denominator_contract=rf.cat[d]['version'],numerator_version=rf.cat[n]['version'],denominator_version=rf.cat[d]['version'],convention=a['convention'],conv=a['convention'],period=o['period'],league=o['league'],season=o['season'],mode=o['mode'],scale=('eventos','equipo-encuentro'))
   active=any(nonneg(r['weight']) for r in rows.values())
   if isinstance(rel,dict) and 'frame' in rel:
    need(a['frame']==b['frame']);scope['frame']=a['frame']
   if isinstance(rel,dict) and 'game' in rel:
    need(len(rows)==1);scope['game']=next(iter(rows))
   scope.update(numerator_sample_id=a['sample_id'],denominator_sample_id=b['sample_id'],contract_version=(rf.cat[n]['version'],rf.cat[d]['version']))
   for key in ('collection','collection_id'):
    if isinstance(rel,dict) and key in rel:
     x=samples[n].get(key);y=samples[d].get(key);need(x is not None and y is not None,I);need(x==y);scope[key]=x
   dec=accreditation(rel,o,scope,active)
   if active:
    need(rel.get('component') is True,I)
    need((rel.get('numerator'),rel.get('denominator'),rel.get('convention'))==(n,d,a['convention']))
    decisions.append(dec)
 for key,r in rows.items():
  w=nonneg(r['weight'])
  if b:
   t=other[key];need(m.utc(r['end'])==m.utc(t['end']) and w==nonneg(t['weight']))
   pair=dict(id=key,numerator=r,denominator=t,weight=w)
  else:pair=dict(id=key,numerator=r,weight=w)
  if not w:
   if not b:accreditation(r.get('basis'),o,historical_scope(team,o,r)|dict(version=r['contract']),False)
   inactive.append(pair|dict(reason='ZERO_WEIGHT'));continue
  x=nonneg(r['value']);decisions.append(declared_decision(r))
  if b:
   y=nonneg(t['value']);need(not component or x<=y)
   ys.append(y);decisions.append(declared_decision(t))
  else:
   basis=r.get('basis');dec=accreditation(basis,o,historical_scope(team,o,r)|dict(version=r['contract']));need(basis.get('convention')==a['convention'])
   decisions.append(dec)
  paired.append(pair);xs.append(x);wts.append(w)
 mass=sum(wts)
 if not mass:return result(N,pairs=paired,inactive=inactive,mass=mass,ess=None,samples=[a,b] if b else [a])
 sx=sum(w*x for w,x in zip(wts,xs))
 den=sum(w*y for w,y in zip(wts,ys)) if b else mass
 detail=dict(id=code,definition=[n,d,mult,component],unit='per_100_passes' if code=='T03' else 'fraction',pairs=paired,inactive=inactive,mass=mass,ess=mass**2/sum(w*w for w in wts),sum_numerator=sx,sum_denominator=den,samples=[a,b] if b else [a],convention=a['convention'])
 if b:
  terms=[(w,x/y) for w,x,y in zip(wts,xs,ys) if y and w]
  detail['mean_individual']=sum(w*v for w,v in terms)*mult/sum(w for w,v in terms) if terms else None
  detail['undefined_individual']=[p['id'] for p,y in zip(paired,ys) if not y]
 return result(mult*sx/den if den else N,decision(o,policy,decisions),**detail)
def profile(team,objective,samples,policy=None):
 try:
  mp.objective(objective);need(team in (objective['team'],objective['rival']))
  need(isinstance(samples,dict))
  v={k:safe(descriptor,team,objective,samples,k,policy) for k in DESCRIPTORS}
  out=dict(team=team,objective=objective,descriptors=v,requested_samples=samples,policy=policy)
 except (Reject,ValueError,KeyError,TypeError,ArithmeticError,AttributeError) as e:
  out=dict(team=team,objective=objective,descriptors={k:result(status(e)) for k in DESCRIPTORS},requested_samples=samples,policy=policy)
 return seal(out,[team,objective,samples,policy])
def adverse(*rs):
 states=[r['state'] for r in rs]
 for s in STAT:
  if s in states:return s
def contrast(a,b,relative):
 err=adverse(a,b)
 if err:return result(err,team=a,rival=b)
 need(a['definition']==b['definition'] and a['convention']==b['convention'] and a['unit']==b['unit'])
 x=num(a['value']);y=num(b['value']);dec='EMIT' if a['decision']==b['decision']=='EMIT' else 'ABSTAIN'
 detail=dict(team=a,rival=b,unit=a['unit'],definition=a['definition'],convention=a['convention'])
 if relative:detail['relative']=result(x/y if y else N,dec)
 return result(x-y,dec,**detail)
def matchup(objective,team_profile,rival_profile,relative=False):
 try:
  mp.objective(objective);need(team_profile['team']==objective['team'] and rival_profile['team']==objective['rival'])
  need(team_profile['objective']==rival_profile['objective']==objective)
  for p in (team_profile,rival_profile):
   need(mp.uid({k:v for k,v in p.items() if k!='materialization_id'})==p['materialization_id'])
   need(profile(p['team'],objective,p['requested_samples'],p['policy'])==p)
  out=dict(objective=objective,direction=[objective['team'],objective['rival']],descriptors={k:safe(contrast,team_profile['descriptors'][k],rival_profile['descriptors'][k],relative) for k in DESCRIPTORS})
 except (Reject,ValueError,KeyError,TypeError,ArithmeticError,AttributeError) as e:out=dict(descriptors={k:result(status(e)) for k in DESCRIPTORS})
 return seal(out,[objective,team_profile,rival_profile,relative])
def base_result(o,base):
 c=mp.objective(o);v,dec,origin=mp.source(base,o,c)
 kind=base['kind']
 estimand='collective' if kind=='CM' else base.get('estimand') if kind=='fixture' else 'appearance' if base.get('field')=='history' else 'conditional' if base.get('field')=='projection' else base.get('field')
 return result(v,dec,origin=origin,estimand=estimand)
def scenario(o,ctx,base):
 if o['unit']!='PLAYER_MATCH':return result(N)
 s=ctx.get('scenario')
 scope=objective_scope(o);scope.pop('role');scope.pop('regime');scope.update(unit=('min',o['unit']),scale=('min','jugador-encuentro'),observation_unit=o['unit'],conv='nominal',convention='nominal')
 dec=accreditation(s,o,scope)
 need(s.get('hypothetical') is True and not any(k in s for k in ('actual','lineup','events','score','actual_minutes')))
 z=s.get('z');need(z in ('S','B','U','N','Q'))
 if z=='Q':return result(I)
 if z in ('U','N'):return result(N)
 need(s.get('role') and s.get('regime'),I)
 if s['role']!=o['role'] or s['regime']!=o['regime'] or o['regime'] not in (z,'ALL'):
  raise Reject(B if s.get('role_verified') is True else I)
 need(s.get('role_verified') is True,I)
 if 'minutes' in s:
  nonneg(s['minutes']);need(s.get('unit')=='min' and s.get('conv')=='nominal')
  origin=base.get('origin',{})
  if origin.get('kind')=='MI' and base.get('estimand')=='conditional':
   e=origin['accreditation']['input']['exposure']
   need(num(s['minutes'])==num(e['minutes']) and s['conv']==e['conv'])
 return result(1,dec,scenario=s,meaning='compatible hypothetical scenario')
def lineage(o,base):
 origin=base['origin'];q=origin['accreditation'];actual=origin['producer'];families={'production','home'};features={o['var']};tags=[]
 if q['kind']=='CM':
  inp=q['input'];record=origin['record'];active=set(record.get('dependencies',[]))
  if 'C' in active or record['model_id'] in ('CM-02','CM-03','CM-06'):families.update(('opposition','concession'))
  if record['model_id'] in ('CM-04','CM-05','CM-06'):families.add('unknown_adjustment')
  tags=list(inp.get('tags',[]))
  settings=inp.get('cfg') or {}
  tags+=list(settings.get('tags',[]))
  if any(r.get('weight')!=1 for b in inp['branches'].values() for r in b['rows']):families.add('recency')
 elif q['kind']=='MI':
  inp=q['input'];field=q['field'];families.add('role')
  if field in ('projection','scenario','conditional','rate'):families.add('exposure')
  if field=='contribution':families.update(('opposition','concession'))
  if field in ('adjusted','regularized','blend'):
   families.add('unknown_adjustment');tags.extend(str(a) for a in inp.get('context',{}))
  if any(r.get('w')!=1 for r in inp.get('sample',{}).get('rows',[])):families.add('recency')
 return dict(families=sorted(families),features=sorted(features),tags=tags,producer_id=actual.get('materialization_id') if actual else q.get('fixture_id'),nonenumerable='source filters and contextual effects require explicit independent review')
def adjust(o,base,ctx,match,sc,e,policy):
 c=mp.objective(o)
 need(c['naturaleza']=='conteo' and not o['var'].startswith('EXP-'),N)
 if base['state'] in STAT:return result(base['state'])
 if o['unit']=='PLAYER_MATCH':
  need(base['estimand'] in ('appearance','conditional'),N)
  if sc['state'] in STAT:return result(sc['state'])
 dated(e,o);mp.check_context(e,o);effect_dec=declared_decision(e)
 need(e.get('authorized') is True,I)
 for k in ('id','family','var','unit','estimand','scale','stage','feature'):need(e.get(k),I)
 need(e['estimand']==base['estimand'] and e['stage']=='context')
 if o['unit']=='PLAYER_MATCH':need(all(e.get(k)==o[k] for k in ('player','role','regime')),I)
 review=e.get('lineage_review');ln=lineage(o,base)
 review_scope=objective_scope(o)|dict(producer=(ln['producer_id'],base['origin']['kind'],base['origin']['record'].get('model_id')),producer_id=ln['producer_id'],producer_materialization_id=ln['producer_id'],model_id=base['origin']['record'].get('model_id'),effect_id=e['id'],estimand=e['estimand'],feature=e['feature'],family=e['family'],stage=e['stage'],scale=e['scale'])
 review_dec=accreditation(review,o,review_scope)
 need(review.get('complete') is True and review.get('independent') is True and review.get('nonenumerable'),I)
 need(e['family'] not in ln['families'] and e['family'] not in ln['tags'] and e['id'] not in ln['tags'])
 need('unknown_adjustment' not in ln['families'],I)
 feature=e['feature'];need(feature in DESCRIPTORS)
 need(o['var'] not in DESCRIPTORS[feature][:2])
 need(e.get('feature_scope') in ('team','contrast'))
 selected=match['descriptors'][feature] if e['feature_scope']=='contrast' else match['descriptors'][feature].get('team',result(I))
 if selected['state'] in STAT:return result(selected['state'],lineage=ln)
 delta=None;beta=None
 if e.get('kind')=='external':
  need(e.get('factor') is not None,I);factor=num(e['factor'])
 elif e.get('kind')=='linear':
  need(e.get('beta') is not None and e.get('reference') is not None,I)
  rp=e.get('reference_proof')
  math_unit=('per_100_passes',) if feature=='T03' else ('fraction','fracción')
  ref_scope=objective_scope(o)|dict(feature=feature,descriptor=feature,scope=e['feature_scope'],unit=('TEAM_MATCH',)+math_unit,observation_unit='TEAM_MATCH',scale=math_unit+('equipo-encuentro',),convention=selected['convention'],conv=selected['convention'],var=tuple(k for k in DESCRIPTORS[feature][:2] if k)+ (o['var'],))
  ref_dec=accreditation(rp,o,ref_scope)
  need(rp.get('scope')==e['feature_scope'] and num(rp['value'])==num(e['reference']))
  need(e.get('beta_unit')==('inverse_per_100_passes' if feature=='T03' else 'inverse_fraction'))
  beta=num(e['beta']);delta=num(selected['value'])-num(e['reference'])
  interval=e.get('interval');need(isinstance(interval,list) and len(interval)==2,I)
  a,b=map(num,interval);need(a<=b);need(a<=num(selected['value'])<=b,I)
  factor=1+beta*delta
 else:raise Reject(B)
 need(factor>0)
 v=rf.adjust(num(base['value']),ln['tags'],e['id'],factor,o['var'])
 need(not isinstance(v,str),v)
 if 'bound' in e:
  need(type(e['bound']) is int and e['bound']>=0)
  need(max(num(v),num(base['value']))<=e['bound'])
 dec=decision(o,policy,[base['decision'],selected['decision'],effect_dec,review_dec]+([sc['decision']] if o['unit']=='PLAYER_MATCH' else [])+([ref_dec] if delta is not None else []))
 return result(v,dec,factor=factor,delta=delta,beta=beta,effect=e,lineage=ln,feature=selected,estimand=base['estimand'])
def bridge(o,base,adjusted,candidate,policy,queries,branch):
 s=base if branch=='base' else adjusted
 if s['state'] in STAT:return result(s['state'])
 need(isinstance(candidate,dict),I)
 need(candidate.get('model') in ('MP-01','MP-02'),N)
 mp.proof(candidate,o)
 candidate_dec=declared_decision(candidate)
 probability_dec=decision(o,policy,[candidate_dec])
 if branch=='context':
  need(candidate.get('estimand') and candidate.get('effect_id'),I)
  need(candidate['estimand']==s['estimand'] and candidate['effect_id']==s['effect']['id'])
  # Derived synthetic fixture is constructed only from the authenticated CT result.
  if 'bound' in s['effect']:
   if 'bound' in candidate:need(candidate['bound']==s['effect']['bound'])
   candidate=candidate|{'bound':s['effect']['bound']}
  ctx_id=adjusted['materialization_id']
  src=dict(kind='fixture',fixture_id=ctx_id,model_id='CT-04',version='1.0.0',estimand=s['estimand'],scale=rf.cat[o['var']]['unidad'],source='synthetic-derived-CT',revision=1,available=o['cut'],state=s['state'],decision=s['decision'],value=s['value'])
  src.update({k:o[k] for k in mp.KEYS if k in o})
 else:
  src=base['origin']['accreditation']
 raw=mp.evaluate(o,src,candidate,policy,queries)
 out=deepcopy(raw)
 if probability_dec=='ABSTAIN':
  out['MP_original']=raw
  out['decision_dependencies']=dict(candidate=candidate_dec,policy=probability_dec)
  if raw['decision']=='EMIT':
   out['decision']='ABSTAIN'
   out['cause']='candidate or CT probability policy abstention'
   for q in out.get('queries',[]):q.update(decision='ABSTAIN',cause=out['cause'])
 if branch=='context' or 'MP_original' in out:
  out['MP_materialization_id']=out.pop('materialization_id')
  if branch=='context':out['CT_link']=dict(materialization_id=ctx_id,producer=base['origin']['producer'],effect=s['effect'],availability=dict(cut=o['cut'],base=base['origin']['accreditation']['available'],effect=s['effect']['available']))
  out['materialization_id']=mp.uid(out)
 return out
def sensitivity(a,b):
 err=adverse(a,b)
 if err:return result(err)
 need(a.get('model')==b.get('model') and a['parameters'].get('r')==b['parameters'].get('r'),N)
 need(len(a['queries'])==len(b['queries']))
 comparisons=[]
 for x,y in zip(a['queries'],b['queries']):
  need(x.get('query')==y.get('query'))
  state=adverse(x,y)
  comparisons.append(result(state if state else num(y['value'])-num(x['value']),'EMIT' if x['decision']==y['decision']=='EMIT' else 'ABSTAIN',query=x.get('query')))
 return result(1,'EMIT' if a['decision']==b['decision']=='EMIT' else 'ABSTAIN',differences=comparisons,meaning='synthetic hypothesis sensitivity')
def evaluate_context(objective,base,context,candidate,policy=None,queries=()):
 o=objective
 br=safe(base_result,o,base)
 try:
  c=mp.objective(o);need(isinstance(context,dict) and isinstance(candidate,dict))
  p=profile(o['team'],o,context.get('team_samples'),policy);q=profile(o['rival'],o,context.get('rival_samples'),policy);match=matchup(o,p,q)
  sc=safe(scenario,o,context,br)
  adj=safe(adjust,o,br,context,match,sc,candidate.get('effect'),policy)
 except (Reject,ValueError,TypeError,KeyError,ArithmeticError,AttributeError) as e:
  p=q=match=None;sc=result(status(e));adj=result(status(e))
 pp=candidate.get('probability',{}) if isinstance(candidate,dict) else {}
 if not isinstance(pp,dict):pp={}
 adj=seal(adj,[o,br,context,candidate,policy])
 prob={k:safe(bridge,o,br,adj,pp.get(k),policy,queries,k) for k in ('base','context')}
 comparison=safe(sensitivity,prob['base'],prob['context'])
 return seal(dict(objective=o,base=br,profiles=[p,q],matchup=match,scenario=sc,adjusted=adj,probability=prob,comparison=comparison,limits=['synthetic hypotheses','no joint inference']),[o,base,context,candidate,policy,queries])
def dispatch(action,**kwargs):
 if action=='profile':return profile(**kwargs)
 if action=='matchup':
  o=kwargs['objective'];p=profile(o['team'],o,kwargs['team_samples'],kwargs.get('policy'));q=profile(o['rival'],o,kwargs['rival_samples'],kwargs.get('policy'))
  return matchup(o,p,q,kwargs.get('relative',False))
 if action=='evaluate':return evaluate_context(**kwargs)
 return result(B)
class Facade:
 def __init__(self):self.cache={}
 def evaluate(self,**args):
  key=mp.uid(args)
  if key not in self.cache:self.cache[key]=dispatch(**args)
  return deepcopy(self.cache[key])
