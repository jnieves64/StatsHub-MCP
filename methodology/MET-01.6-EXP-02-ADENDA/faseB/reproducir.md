# Comprobación local
Desde la raíz intacta del proyecto, con Python estándar, fuentes y referencias locales originales.

    $py = '.\methodology\MET-01.2\.venv\Scripts\python.exe'
    $inicio = '.\methodology\MET-01.6-EXP-02-ADENDA\lanzar.py'
    & $py -I -B -S -X utf8 $inicio faseB/inicioB.py verificarB.py

Para reproducir únicamente en una réplica separada del árbol al término de A, conservar el paquete A, sus archivos, referencias y preacta. Usar el directorio faseB para los scripts y documentos nuevos. Ejecutar primero preparar.py con trabajo vacío. En esa réplica sustituir exclusivamente los tres archivos de trabajo por los de motor del ZIP B tras comprobar sus hashes. Mantener los módulos históricos de dos. No copiar resultados de procesos previos al directorio de ejecución. Los diffs distinguen el precedente de las intervenciones nuevas.

    & $py -I -B -S -X utf8 $inicio faseB/inicioB.py ejecutar.py A
    & $py -I -B -S -X utf8 $inicio faseB/inicioB.py mutarB.py
    & $py -I -B -S -X utf8 $inicio faseB/inicioB.py ejecutar.py B

Comparar los dos JSON sintéticos por SHA-256. No volver a sellar las evidencias de la ejecución ya emitida. La reproducción independiente requiere los paquetes históricos por hash y los inventarios corresponden al equipo original.