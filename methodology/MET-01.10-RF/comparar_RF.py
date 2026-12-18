from comparar import check,lookup
def check_RF(c,out):
 expected=dict(c['expected'])
 literals={k:expected.pop(k)['literal'] for k in list(expected) if isinstance(expected[k],dict) and 'literal' in expected[k]}
 errors=check(dict(expected=expected),out)
 for k,v in literals.items():
  try:
   if lookup(out,k)!=v:errors.append([k,lookup(out,k),v])
  except (KeyError,TypeError,IndexError):errors.append([k,'missing',v])
 return errors
