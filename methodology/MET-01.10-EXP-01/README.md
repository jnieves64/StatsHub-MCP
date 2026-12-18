# MET-01.10 — dependencia estadística

Python local y biblioteca estándar. Desde la carpeta extraída:

```powershell
py -B demo/demo_MD.py
py -B ensayar_v3.py
py -B integracion.py
py -B detectar.py
py -B verificar.py
```

El módulo demo/dependencia.py proporciona evaluate_dependency(pair,sources,relation,candidate,policy,queries) y Facade().evaluate(**entrada). Ver demo/entrada_MD_final.json. pair.x/y son objetivos canónicos; sources.x/y de clase MP o CT contienen las entradas para ejecutar los productores reales. relation declara kind, x/y, estimandos, fuente, revisión, disponibilidad, autorización y condición de comparabilidad, y las condiciones adicionales de identidad/subconjunto/partición cuando proceda.

candidate.model selecciona MD-01/02/03/04. MD-02 recibe sample con frame, rows por lado, convención y procedencia; los registros declaran juego histórico, ID, finalización, disponibilidad y peso. MD-03 exige independence acreditada. MD-04 exige binomial.p acreditado y padre MP-01/02/03/04. Las muestras empíricas y las fuentes marginales externas conservan sus leyes, con require_equal para cotejo completo cuando sea necesario.

Consultas: op=and/or/conditional con x/y eventos (pmf,cdf,ge,range de umbrales enteros), pmf conjunta con x/y enteros, marginal con axis y event, sum con event cuando disyunción acreditada, table con rangos x/y. Las cotas estructurales no degeneradas conservan value=null y ABSTAIN. El error numérico y la tolerancia son independientes de cotas estructurales. El presupuesto se comparte entre todas las subconsultas y sumas internas de cada consulta; tras agotamiento, la consulta se abstiene con cota diagnóstica conservadora. Las demás mantienen sus resultados.

La demostración ejecuta CM/CT/MI/MP certificados en sus versiones previas, muestra padre contextual 18 e hija 6; compara frecuencia empírica, cotas y producto autorizado sobre los mismos eventos; incluye cotas individuales y rechazo de independencia ausente.
