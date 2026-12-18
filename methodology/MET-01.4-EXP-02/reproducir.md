# Verificación y repetición en PowerShell
Desde la raíz del proyecto con los dos documentos normativos verificados en Descargas. El paquete extraído en $fuente conserva los archivos del experimento y permite verificación sin reejecutar los módulos históricos.

~~~powershell
$python = (Resolve-Path '.\methodology\MET-01.2\.venv\Scripts\python.exe').Path
$fuente = Read-Host 'Carpeta del ZIP extraído'
& $python -I -B -S -X utf8 (Join-Path $fuente 'verificar.py')
~~~

## Reejecución solo en raíz aislada sin EXP-02
Se requieren MET-01.2, MET-01.3, MET-01.3-EXP-02 y MET-01.4 íntegros. No apuntar a la raíz ya experimentada. El script de preparación rechaza colisiones. Primero congelar sobre las copias sin modificar y luego incorporar las correcciones. Las operaciones se limitan al árbol nuevo.
~~~powershell
$destino = '.\methodology\MET-01.4-EXP-02'
& $python -I -B -S -X utf8 (Join-Path $fuente 'preparar.py')
if ($LASTEXITCODE -ne 0) { throw 'Preparación fallida' }
& $python -I -B -S -c "from pathlib import Path;import sys;f,d=map(Path,sys.argv[1:]);[(d/k).write_bytes((f/k).read_bytes()) for k in ('lanzar.py','congelar.py')]" $fuente $destino
& $python -I -B -S -X utf8 "$destino\lanzar.py" congelar.py
if ($LASTEXITCODE -ne 0) { throw 'Congelación fallida' }
& $python -I -B -S -c "from pathlib import Path;import sys;f,d=map(Path,sys.argv[1:]);assert (d/'sello.json').read_bytes()==(f/'sello.json').read_bytes();[(d/p.name).write_bytes(p.read_bytes()) for p in f.iterdir() if p.suffix=='.py' or p.name=='reproducir.md']" $fuente $destino
if ($LASTEXITCODE -ne 0) { throw 'Diferencia de sello' }
foreach ($paso in 'historico.py','regresar.py original','regresar.py corregido','pruebas_PC.py A','pruebas_PC.py B','mutaciones_PC.py','matriz_PC.py','contraste.py','rendimiento.py','cerrar.py','paquete.py','verificar.py') {
  $argumentos = $paso.Split(' ')
  & $python -I -B -S -X utf8 "$destino\lanzar.py" @argumentos
  if ($LASTEXITCODE -ne 0) { throw $paso }
}
~~~
Los archivos PC_inicial.csv e incidencia_MUT15.csv corresponden al desarrollo inicial. No se recrean en la repetición final. Los PID, los tiempos, el inventario local y los hashes del ZIP pueden variar. La comprobación de resultados matemáticos se realiza por versión.