# Reproducción local desde la raíz en PowerShell
Conservar las nueve entradas en las ubicaciones relativas y de Descargas que comprueba pre.py y los componentes locales históricos, incluido sandbox para la verificación actual. Mantener pausadas las ediciones. Verificar el paquete en el entorno original con

    $py = '.\methodology\MET-01.2\.venv\Scripts\python.exe'
    $run = '.\methodology\MET-01.6\inicio.py'
    & $py -I -B -S -X utf8 $run verificar.py

Para reproducir cálculos usar exclusivamente una copia aislada del proyecto sin MET-01.6. Ejecutar pre.py desde el material de auditoría externo con los mismos indicadores. Este paso crea el directorio y las dependencias. Copiar allí los scripts propios y los documentos md, manteniendo los antecedentes iniciales txt e inicial*.json como evidencia histórica. Ejecutar en orden, deteniéndose ante cualquier error

    & $py -I -B -S -X utf8 $run oraculo.py
    & $py -I -B -S -X utf8 $run ensayo.py A
    & $py -I -B -S -X utf8 $run ensayo.py B
    & $py -I -B -S -X utf8 $run mutar6.py
    & $py -I -B -S -X utf8 $run medir.py
    & $py -I -B -S -X utf8 $run control.py
    & $py -I -B -S -X utf8 $run cerrar.py
    & $py -I -B -S -X utf8 $run verificar.py

Comparar los hashes de A y B. PID, tiempos y empaquetado pueden variar.