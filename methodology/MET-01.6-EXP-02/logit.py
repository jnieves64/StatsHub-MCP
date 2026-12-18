from plan import build
from transporte import *
import ajuste
print(dump(ajuste.coefficient('DIS-04',0,'sintético',known,3,proof=build()[0]['PC-MC10.eta3']['input']['proof'])))