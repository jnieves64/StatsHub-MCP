# Adenda de cierre MET-01.5-EXP-02 · v1.0.0

Dictamen experimental PASS en los cinco criterios, limitado a los casos sintéticos. Remitir a auditoría independiente. Se conserva N2. HA-10 y HA-27 a HA-31 quedan a decisión posterior. No se inició MET-01.6.

## Entradas y alcance

Se verificaron los 6.832 bytes de la adenda y su SHA-256 1b31e0b2366cf965fc724bbc88ba23b45674e7b57598c108f95e3e43fd5d9200. ZIP previo de 115.282 bytes, 44 miembros y 43 entradas de manifiesto, CRC correcto, SHA-256 ae61d14b79dc5cbc16ae0bd4cc8d08e7b4bc69bf1628bf2c6b134e1146c57ba0. Se verificaron los documentos normativos y las dependencias del inventario anterior. Los 362 archivos registrados antes y después coinciden. El alcance añade los archivos raíz de EXP-02 al inventario anterior y excluye temporales, cachés, entornos virtuales y copias recursivas de trabajo.

## Contraste

Se congelaron 20 variantes antes del cambio. original.json registra su ejecución en copias verificadas del código anterior. Los registros proceso1 y proceso2 corresponden al código final. Los datos de prueba y expectativas constan en residuos.py, objetivos.json y los oráculos originales.

- AC-01 PASS. Con 3600 sin unidad se obtenía 27/122. Sin convención se aceptaban los 90 minutos. Ahora la falta de acreditación o disponibilidad al corte produce INCOMPLETE para ese par y una incompatibilidad explícita produce INVALID. Se conservan los seis resultados 9, 3, 9/4, 9, 15/2 y 8, los pares 1 y 2, 60 minutos, cobertura 1/2 y 4 acciones excluidas. La duración sin unidad permanece en evidencia sin sumarse. Precisión desconocida con unidad y convención válidas conserva FE-05.
- AC-02 PASS. La revisión futura provocaba INVALID o INCOMPLETE al faltar el fin. Se descarta por disponibilidad o fin antes de validar el marco. Bajo permutación se preservan la muestra y las identidades derivadas. Se mantienen los diagnósticos de fechas insuficientes y conflictos vigentes.
- AC-03 PASS. El perfil con U o N contradictorio daba 10/3. La proyección operativa conserva solo 3 y 2 entre cuatro encuentros, media 5/2 y cobertura de oportunidad 3/4. ES01=5, ES03=5/3 y ES05=15/2. Se preservan el 5 y los 90 minutos originales, junto con el diagnóstico de contradicción. Q no genera cero estructural.
- AC-04 PASS. Se reejecutaron PC-EP01–08, FE01–16, PT01–30 y EX01–06. FE07 mantuvo A/B, 7 acciones, 135 minutos, 14/3, cobertura 1/2 y exclusiones 2 y 30. Se reinyectó en memoria únicamente el mutante de PC-EP01 por cambio directo en selección. Se detectó el total erróneo 105 en lugar de 9. Se conservaron por ID los 12 PC restantes, EX07, cuatro mutaciones correctivas, diez previas y 722 regresiones históricas. No se repitieron campañas ni benchmark.
- AC-05 PASS. Huella matemática común e8748eda7d290508fdf91ed29c3a482c7a22a1665cbe3325c61ce79d097ce185 sin PID. Los registros permiten comprobar la igualdad y la preservación sin ejecutar el motor.

## Cambios y límites

adaptar.py separa la duración y la producción originales de su admisión operativa. La convención objetivo de esta integración es nominal en minutos. El auxiliar estimate de la copia de motor.py necesitó una opción de convención objetivo porque el rechazo global anterior impedía excluir solo un par y su duración incompatible. La ruta sin esa opción mantiene el control global original. No se cambiaron fórmulas, oráculos ni MET-01.4. La evidencia no acredita suficiencia estadística ni disponibilidad real.

## Verificación

Ejecutar python -I -B -S verificar_adenda.py junto al ZIP. Comprobar además la huella externa suministrada. El verificador lee registros, sin importar motores. Para reproducir en una réplica con destino inexistente, ejecutar preservar.py desde la raíz, copiar los scripts auxiliares, ejecutar congelar_adenda.py e inicio.py residuos.py original sobre la copia previa, incorporar adaptar.py y motor.py del paquete y ejecutar inicio.py residuos.py proceso1 y proceso2 en sesiones separadas. Terminar con mutacion.py y cierre.py. Usar Python local con -I -B -S -X utf8 y rutas a los scripts desde la raíz. No sobrescribir evidencias existentes.
