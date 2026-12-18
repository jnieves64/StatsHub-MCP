# Verificación en la raíz original
    $py = '.\methodology\MET-01.2\.venv\Scripts\python.exe'
    $run = '.\methodology\MET-01.6-EXP-02\inicio.py'
    & $py -I -B -S -X utf8 $run comprobar.py

Para reproducir en un entorno aislado sin EXP-02, usar el mismo árbol histórico y las entradas de entradas.json. Extraer el paquete propio fuera del proyecto, ejecutar pre.py con los mismos indicadores desde la raíz y copiar los instrumentos nuevos sin reemplazar las cuatro copias históricas. Ejecutar mediante el prefijo anterior sustituyendo comprobar.py por plan.py, sellar.py, puente.py, base_extra.py y original.py en orden. Conservar la incidencia de cronología del experimento original. Incorporar desde el paquete las versiones corregidas de transporte.py, colectivo.py, ajuste.py y ensayo.py solo en esa nueva copia. Continuar con

    & $py -I -B -S -X utf8 $run probar.py prueba
    & $py -I -B -S -X utf8 $run mutantes.py
    & $py -I -B -S -X utf8 $run probar.py A
    & $py -I -B -S -X utf8 $run probar.py B
    & $py -I -B -S -X utf8 $run cerrar2.py
    & $py -I -B -S -X utf8 $run comprobar.py

Conservar los documentos md y mutantes_inicial.txt como antecedentes. Comparar la proyección de procesos.json. Los tiempos, PID y bytes del contenedor pueden variar.