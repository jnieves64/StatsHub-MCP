# MET-01.8-RF - ejecucion local

Desde el directorio extraido, con Python local y biblioteca estandar:

```powershell
py -B demo/demo_probabilistico.py
py -B ejecutar_RF_v3.py
py -B integracion.py
py -B detectar_RF.py
py -B verificar_RF.py
```

El motor final esta en demo/probabilistico.py. Mantiene evaluate(objective, source, candidate, policy=None, queries=()) y Facade().evaluate(**entrada). La entrada integrada de ejemplo es demo/entrada_probabilistica.json. Los motores anteriores se conservan identicos. Las salidas adicionan la identidad de implementacion MET-01.8-RF y, para la mezcla, la lista de dependencias activas que se abstienen.

Las bases de proporcion requieren fecha propia available. Las observaciones historicas admiten su propia identidad de encuentro y fecha de fin; si -sta existe, debe preceder al corte y no ser posterior a available. Los fixtures sinteticos explicitos pueden declarar disponibilidad sin fecha de fin; otras fuentes requieren el fin. Valores futuros se excluyen antes de leer peso, valor o escala. Una media de productor incompatible impide emitir.
En mezclas, el perfil MI real acredita la identidad, regimen, pesos y medias de los componentes; la decision global del productor conserva su efecto. Las decisiones explicitas ABSTAIN de componentes activos bloquean emision. En una combinacion generica se exige autorizacion, estimando, escala, estado y decision de sus componentes, sin usar estados de no participacion individual. Un componente sintetico explicito se evalua sobre el objetivo de su fixture, comprobando cualquier contexto propio declarado. Las proporciones de no participacion carecen de valor: una mezcla condicionada puede excluirlas sin producir una proporcion cero.

El motor NB2 usa la serie alternante escalada para mu/r <= 1/8 y logaritmo directo fuera de esa region; preserva la parametrizacion y las recurrencias. Se propaga a la cota de probabilidad la incertidumbre del logaritmo y de la suma, con abstencion ante presupuesto o representacion insuficientes. El limite de recursos y la tolerancia del API permanecen iguales a los de EXP-01.

Los instrumentos originales (ensayar.py, detectar.py, congelar.py) se conservan como evidencia historica. Los ejecutores RF y sus versiones corresponden a esta revision. No es necesario ejecutar las campanas historicas para reproducirla.
