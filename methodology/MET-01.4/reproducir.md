# Reproducción local en PowerShell

Ejecutar desde la raíz del proyecto. Se necesitan los documentos originales autorizados en Descargas y los tres directorios históricos con manifiestos intactos. El modo de verificación no ejecuta componentes históricos. El ZIP conserva los resultados, no las copias de los módulos previos. No usar Git ni red.

## Verificación independiente de la entrega existente
```powershell
$python = (Resolve-Path '.\methodology\MET-01.2\.venv\Scripts\python.exe').Path
& $python -I -B -S -X utf8 .\methodology\MET-01.4\verificar4.py
```

## Repetición completa en una copia de trabajo independiente
Usar exclusivamente una raíz aislada con la misma estructura y sin un directorio MET-01.4 preexistente. Colocar los scripts nuevos de la entrega en un directorio externo de solo lectura indicado por $fuente. El primer paso se detiene si ya existe el destino. Conservar los resultados anteriores fuera de esa raíz. Los hashes de proyecto dependen del árbol de partida.

```powershell
$python = (Resolve-Path '.\methodology\MET-01.2\.venv\Scripts\python.exe').Path
$fuente = Read-Host 'Directorio externo con los scripts verificados'
& $python -I -B -S -X utf8 (Join-Path $fuente 'base4.py')
if ($LASTEXITCODE -ne 0) { throw 'Prevalidación fallida' }
$destino = (Resolve-Path '.\methodology\MET-01.4').Path
& $python -I -B -S -X utf8 -c "import pathlib,sys;src,dst=map(pathlib.Path,sys.argv[1:]);[(dst/f.name).write_bytes(f.read_bytes()) for f in src.iterdir() if f.suffix in ('.py','.txt') or f.name=='reproducir.md']" $fuente $destino
foreach ($archivo in 'oraculo.py','matriz.py','historico.py','ensayo.py','mutar.py','ampliacion.py','contraste4.py','medir4.py','cerrar4.py','paquete4.py','verificar4.py') {
    & $python -I -B -S -X utf8 -c "import runpy,sys;sys.path.insert(0,sys.argv.pop(1));runpy.run_path(sys.path[0]+'/'+sys.argv.pop(1),run_name='__main__')" $destino $archivo
    if ($LASTEXITCODE -ne 0) { throw $archivo }
}
```

La ejecución inicial usó el mismo intérprete aislado y runpy. La prevalidación se ejecutó desde entrada estándar antes de crear el directorio. Los inventarios y los archivos normativos son externos al motor. Las pruebas congeladas deben revalidarse antes de cualquier comparación. Los archivos iniciales de diagnóstico se conservan con extensión txt y no se ejecutan. No se necesitan los tiempos preliminares para repetir la serie aceptada. Los tiempos, PID, hashes del paquete y memoria no son resultados matemáticos reproducibles. Para el benchmark se emplean procesos independientes, una fase de memoria y otra temporal. Las carpetas de trabajo guardan avances por escenario y no deben reutilizarse entre versiones.
