# Demostración local
En PowerShell desde la raíz del proyecto, ejecutar

    $py = '.\methodology\MET-01.2\.venv\Scripts\python.exe'
    $dir = '.\methodology\MET-01.7-EXP-01'
    & $py -I -B -S -X utf8 "$dir\demo.py" "$dir\demo_entrada.json"

Desde la carpeta extraída también funciona python -I -B -S -X utf8 demo.py. Sin argumento usa demo_entrada.json. La salida íntegra esperada está en demo_salida.json. No hace falta conectividad. Mantener rf junto con individual.py. Usar un proceso Python dedicado porque los módulos históricos preparan rutas de importación y bloquean sockets mediante un hook.

## API directa
Desde la carpeta que contiene individual.py

    import json
    from pathlib import Path
    from individual import estimate_individual, Facade
    request = json.loads(Path("demo_entrada.json").read_bytes())[0]
    result = estimate_individual(**request)
    assert result == Facade().estimate(**request)
    print(result["results"]["projection"])

Los cinco campos de entrada son objective, sample, exposure, context y policy. La demo fija los nombres y tipos del contrato v1.0.0. Los datos sin valor llevan null y un estado. Los decimales de pesos se interpretan como racionales decimales. Los resultados numéricos admiten Fraction(texto). Consultar siempre state y decision. scenario es la mezcla hipotética y conditional condiciona a aparición. Los instantes deben incluir zona.

## Verificación y reproducción
En el entorno original con fuentes intactas

    & $py -I -B -S -X utf8 "$dir\inicio.py" verificar.py

Para repetir fuera de las evidencias originales usar una réplica del proyecto con la misma estructura y fuentes, y una carpeta de ejecución nueva. Copiar el contenido ejecutable del paquete, los JSON de fixtures, impacto, riesgos y entrada de demo, y rf. Conservar los nombres de las rutas relativas. Desde la raíz de la réplica ejecutar con nombres de salida nuevos

    & $py -I -B -S -X utf8 "$dir\inicio.py" ensayo2.py Replica1
    & $py -I -B -S -X utf8 "$dir\inicio.py" ensayo2.py Replica2

Comparar SHA con P1.json y P2.json. Para repetir detectores en la réplica cargar P1.json y P1_log.json, sin resultados de mutación previos, ejecutar mutar_replay.py y mutar4.py mediante inicio.py. No ejecutar mutar.py como verificador final, pues es el intento histórico con una alteración sobreviviente. Los informes iniciales, el preprocesamiento, los diffs y ambos sellos se conservan para revisión.