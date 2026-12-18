# MET-01.5-EXP-01 · Continuación controlada

Dictamen experimental PASS. CA-EP14 pasa de BLOCKED a PASS por completar las dependencias históricas. Se mantienen los otros quince criterios. HA-10 permanece abierto y MET-01.5 en N2, sujeto a MET-01.5-D.

## Aclaración autorizada

El usuario autorizó expresamente la excepción mínima al apartado 7 de la versión 1.0.0 para completar los 82 subcasos, incluidos EX-M06, EX-D06, EX-D08, EX-D12 y EX-D15 y su consolidación indispensable. No se cambió la normativa. No hubo campañas adicionales. Se preservó el ZIP inicial dd868e8bfdd7e2fe0a87158e260e3582d97c426c35f538ac437cb5f13424f3ba y una segunda copia binaria original_BLOCKED.zip. inicial/ reproduce sus 41 miembros sin cambios. Su dictamen y sus incidencias corresponden al primer intento.

## Ejecución y reconciliación

Se utilizó el controlador historico.py de la copia de MET-01.4-EXP-02, redirigiendo los resultados a continuacion. La ejecución aislada exige dos ramas A y B para las huellas. Las mutaciones están dentro de esas baterías y los controles de cierre dependen de sus salidas completas. Las mediciones integradas se realizaron una vez por configuración y repetición requerida (12 y 24). Los oráculos históricos de FD-01 registraron de nuevo la discrepancia conocida en la fase previa de MET-01.3. La suite utilizó su propia adenda aprobada. No hubo fallos funcionales nuevos.

- MET-01.2, 197 repetidos y 8 nuevos (5 EX-M06 y 3 PT-M20).
- MET-01.3 EXP-01, 236 repetidos y 24 nuevos (PT-D30, 10 EX-D06, EX-D07 y 12 EX-D08).
- MET-01.3 EXP-02, 137 repetidos y 50 nuevos (2 PT-D60, 10 EX-D12, 5 EX-D13, 3 EX-D14, 27 EX-D15 y 3 EX-D16).
- MET-01.4 EXP-02, 70 conservados tras verificar el paquete, las salidas y los componentes protegidos.

Las 570 identidades repetidas se cotejaron campo por campo con la captura inicial. Cada rama ejecutó 202, 236 y 147 casos internos respectivamente, además de las mutaciones integradas que la suite trata separadamente. La segunda rama verifica reproducibilidad. Se cuenta una sola vez cada combinación de suite, grupo y caso. Se obtuvieron 722 aprobados, cero fallidos y cero pendientes. Los procesos históricos y sus hashes figuran en procesos.json. integrados.json conserva las medidas y las mutaciones de MET-01.3. Las de MET-01.2 figuran en historicas.json. Los resultados de MET-01.5 se verificaron desde sus registros sin volver a ejecutarlos. La comparación final cubre los 261 archivos del inventario inicial y se revalidaron los dos documentos normativos. Alcance exclusivamente sintético.

## Verificación

Ejecutar python -I -B -S validar.py MET-01.5_evidencias_auditoria_completadas.zip junto al paquete. Solo lee registros. Los comandos empleados en el entorno local fueron python -I -B -S -X utf8 continuacion/continuar.py y python -I -B -S -X utf8 continuacion/consolidar.py desde MET-01.5. Requieren la disposición inicial de copias verificadas y una carpeta de resultados históricos nueva para una ejecución independiente. No lanzar sobre evidencias previas. Se recomienda remitir el resultado a MET-01.5-D.
