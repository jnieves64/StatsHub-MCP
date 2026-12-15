# INV-05 · Diseño arquitectónico candidato

14 de diciembre de 2026 · Revisión documental local · Sin autorización de producción

**Recomendación.** Elegir B, un núcleo Python modular local operado por línea de comandos, con integración MCP intercambiable y control de consumo compartido. Separar la recepción verificable de la transformación deportiva permite corregir una regla y repetir el cálculo sin otra solicitud, siempre que el almacenamiento y reprocesamiento estén permitidos. No implementar ahora una GUI, un servicio permanente ni un modelo predictivo.

## Evidencia y diferencias con la propuesta

| Alcance | Hecho disponible | Pendiente |
|---|---|---|
| INV-03 | Según el antecedente real aportado, OAuth, inicialización y catálogo de 30 herramientas con cero consultas estadísticas | Vigencia, lectura concreta, renovación, esquemas y derechos |
| INV-04.1 | Auditoría de Python 3.15.3, mcp 2.3.0 y httpx2 2.18.1 | Integración de componentes dispersos |
| INV-04.2 | 12 pruebas y 41 cuerpos sintéticos comparados | Captura del transporte real y posibles variantes |
| INV-04.3 | 16 pruebas y dos cortes adicionales. Reanudación de 7 pendientes tras 23 confirmadas | Recuperación entre almacenes distintos |
| INV-04.4 | 20 pruebas, 29 escenarios y 20 ventanas simuladas. Para 30 llamadas, 36 frente a 180 intercambios HTTP | Contabilidad comercial, tolerancia a concurrencia y duración de análisis |

Los resultados proceden de expedientes previos. No se ejecutaron nuevas baterías. Menos HTTP no acredita menor gasto comercial. La simulación de 45 minutos cubrió 210 obligatorios bajo una cuota artificial de 240. No permite elegir 45 minutos de extracción ni afirmar que 15 bastarán para el análisis.

## Ruta propuesta

1. Aprobar como orientación la [arquitectura de nueve capas](arquitectura_propuesta.md) y los principios de reversibilidad, identidad, plazo único y custodia local. Consultar la [comparación de 12 criterios](matriz_alternativas.csv). A depende de una plataforma de IA. C podría reutilizar B, pero incrementa trabajo de operación antes de demostrar utilidad.
2. Reutilizar selectivamente el [inventario de 34 componentes](inventario_componentes.csv). La clasificación principal indica el uso recomendado en esta etapa. Un componente adaptable puede requerir además prueba real y permiso.

| Código | Clasificación | Cantidad |
|---|---|---:|
| D | Reutilizable directamente | 4 |
| A | Reutilizable mediante adaptación | 15 |
| X | Exclusivamente experimental | 5 |
| P | Pendiente de implementación | 6 |
| V | Pendiente de validación real | 2 |
| C | Dependiente de condiciones comerciales o legales | 2 |

3. Antes de compartir ejecuciones, validar el [libro global](politica_consumo_global.md) con competencia por el último permiso y el [almacenamiento separado](estrategia_persistencia.md) con cortes entre confirmaciones. El código anterior aplica límites por base. La selección de la primera ejecución en Budget y el identificador fijo R impiden tratar ese código como coordinador global.
4. Usar el [modelo conceptual](modelo_conceptual_deportivo.md) para formular preguntas al proveedor. Las claves, omitidos, revisiones y unidades se resolverán con respuestas autorizadas. Los [contratos estadísticos](contratos_procesamiento.md) separan cobertura, suficiencia, cálculo y reproducibilidad.
5. Medir la [ventana integral](politica_operativa_60min.md) desde la preparación hasta el cierre. Aplicar la [estrategia operativa](seguridad_y_configuracion.md) sin guardar secretos por defecto.
6. Revisar las [14 decisiones](decisiones_arquitectonicas.md) y [17 riesgos](matriz_riesgos.csv). Los riesgos críticos son permiso de uso, gasto externo, secretos, restauración de datos eliminados y cargos nuevos. La prioridad es cualitativa, sin probabilidades estimadas.

## Condiciones para avanzar

La [propuesta INV-06](plan_INV-06.md) mantiene presupuesto autorizado cero hasta contar con condiciones verificadas y aprobación explícita. El usuario decidirá finalidad, perfil, autorización OAuth, herramienta y argumentos, topes por dimensión, custodia, plazo y destino de datos. Los permisos del proveedor son una condición independiente. Una lectura mínima no valida producción. Si el proveedor no permite conservar originales, revisar el objetivo antes de cualquier piloto que lo exija.

## Integridad y archivos

Se compararon los siete archivos originales auditados en INV-04.1 y 7.055 archivos de INV-04.1 a INV-04.4. El [resumen estructurado](resultados.json) contiene la huella agregada antes y después, con método reproducible. El alcance comprende main.py, src/client.py, src/auth.py, src/storage.py, src/callback_server.py, requirements.txt, .gitignore y todos los archivos regulares enumerados en las cuatro investigaciones. No incluye entorno virtual ni archivos de credenciales. Véanse las [fuentes locales](fuentes.md).

La entrega es exclusivamente documental. No se crearon una aplicación, tablas deportivas, simuladores, credenciales ni configuraciones operativas. No se autoriza ninguna llamada mediante este diseño.
