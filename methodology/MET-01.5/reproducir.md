# Reproducción local

Para verificar los registros sin ejecutar el motor, colocar verificar.py al lado del ZIP y ejecutar python -I -B -S -X utf8 verificar.py. El SHA externo debe contrastarse por separado.

Para reejecutar, utilizar una copia limpia del proyecto con las mismas dependencias, sin un MET-01.5 preexistente. Crear methodology/MET-01.5 únicamente en esa copia y colocar allí los scripts, con ambas especificaciones y protocolos de MET-01.4 y MET-01.5 en Downloads. Preservar el ZIP original por separado. Desde la raíz en PowerShell ejecutar

~~~powershell
$py = '.\methodology\MET-01.2\.venv\Scripts\python.exe'
$dir = '.\methodology\MET-01.5'
& $py -I -B -S -X utf8 "$dir\pre.py"
& $py -I -B -S -X utf8 "$dir\oraculo.py"
& $py -I -B -S -X utf8 "$dir\inicio.py" prueba.py A
foreach ($script in 'matriz.py','mutar.py','reg4.py','parciales.py','medir.py','repro.py') {
  & $py -I -B -S -X utf8 "$dir\inicio.py" $script
  if ($LASTEXITCODE) { throw $script }
}
& $py -I -B -S -X utf8 "$dir\pre.py" post
& $py -I -B -S -X utf8 "$dir\inicio.py" paquete.py
~~~

Detenerse ante errores y comparar sello.json con el original. Los tiempos del informe corresponden a la ejecución inicial. La ruta parcial reproduce el bloqueo del apartado 7. El verificador de registros no reejecuta las pruebas.
