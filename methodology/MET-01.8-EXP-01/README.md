# MET-01.8 - motor de distribuciones marginales

Python local 3.15, biblioteca estandar. Desde la carpeta extraida, PowerShell:

```powershell
py -B demo/demo_probabilistico.py
py -B ensayar.py
py -B integracion.py
py -B detectar.py
py -B verificar.py
```

API: `demo/probabilistico.py`, `evaluate(objective, source, candidate, policy=None, queries=())` y `Facade().evaluate(**entrada)`. Las entradas se ilustran en demo/entrada_probabilistica.json. El objetivo usa el contrato CM/MI: identidad, participantes, liga, temporada, variable, periodo, modalidad, unidad, version, corte, inicio. source.kind = CM (llamada direct con input), MI (llamada estimate_individual con input y field) o fixture (acreditacion sintetica identificada). source y candidate tienen fuente, revision, disponibilidad. Candidate contiene model, hypothesis y los parametros especificos; MP-03 requiere fixed, y las proporciones requieren basis; MP-05 requiere partes acreditadas y pesos. No se estiman parametros.

Las consultas declaran op=pmf/cdf/ge con k, range/table con a,b inclusivos. Proporciones aceptan umbrales racionales; conteos requieren enteros. budget y tolerance opcionales limitan el calculo, con valores por defecto 20000 operaciones y 1e-12. El limite de implementacion es un millon de operaciones y tolerancia minima 1e-70. Las consultas no habilitadas conservan estado y ABSTAIN. Las salidas incluyen config_id, materialization_id, origen real del productor (si CM o MI), parametros, momentos, soporte, decision y resultados por consulta. Fracciones exactas se serializan como cadenas. Las probabilidades aproximadas se emiten como numero con error estimado y tolerancia. La cola infinita se suma con cota geometrica del resto; se usa Decimal de 90 cifras y se a?ade margen de aritmetica y conversion. Si las operaciones o la representacion no permiten satisfacer el presupuesto, INCOMPLETE. Tabla finita conserva masa omitida.

La demostracion usa CM-02 con media 15 y MI-05 con media 189/100. Los ensayos binomiales, la dispersion NB y la muestra empirica son supuestos sinteticos explicitamente configurados. No constituyen estimacion empirica de parametros deportivos. Los archivos demo/rf y demo/individual.py son copias verificadas de los motores previos.
