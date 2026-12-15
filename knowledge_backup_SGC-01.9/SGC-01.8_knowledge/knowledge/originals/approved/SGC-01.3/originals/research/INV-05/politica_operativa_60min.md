# Operación integral en un máximo de 60 minutos

El reloj empieza al aceptar la operación, antes de preparar y autenticar. Persistir inicio UTC y vencimiento único D igual al inicio más 3.600 segundos, o un límite menor autorizado. El análisis, la escritura final y el cierre pertenecen a esa misma ventana. Ningún reinicio, reconexión o cambio de PID modifica D.

| Etapa | Obligación de salida | Acción si no cabe |
|---|---|---|
| Preparación | Validar permisos, saldo, reloj, disco, configuración, identidad de plan y catálogo | Terminar sin lanzar consultas fuera de autorización. |
| Extracción | Confirmar captura y estados por trabajo | Congelar opcionales, después toda admisión. |
| Normalización | Publicar revisiones válidas con rechazo explícito | Reducir al subconjunto coherente y contar faltantes. |
| Procesamiento | Seleccionar muestra y calcular reglas autorizadas | Evitar métricas que carecen de datos o tiempo suficiente. |
| Generación | Entregar artefacto local y manifiesto o diagnóstico mínimo | Etiquetar parciales y registrar omisiones. |
| Cierre | Consolidar estados, liberar recursos y dejar pendientes identificados | Conservar cargos inciertos y recuperación para otra ejecución autorizada. |

## Presupuesto adaptativo

Para cada candidato calcular el menor entre D y su fecha límite. Restar hora efectiva, coste superior estimado de normalización remanente, análisis, generación, drenaje de intentos, persistencia y cierre, más margen de incertidumbre. Añadir al coste estimado la carga posterior generada por ese trabajo. Admitir solo si caben el intento, sus dependencias obligatorias aún necesarias y las reservas, dentro del límite de extracción y del horizonte de reintento. No duplicar costes ya contabilizados. Sin evidencia de solapamiento utilizar la suma conservadora. Para etapas concurrentes medidas se podrá validar un camino crítico.

La primera estimación usa límites operativos explícitos y revisables. Sin estimación defendible, reducir alcance o bloquear. Actualizar por grupo, tamaño de respuesta y equipo con costes observados, colas, dispersión y valores extremos. El P95 con margen de INV-04.4 es un candidato para comparar, sin convertirlo en garantía. No asumir que los servidores externos imitan el reloj virtual.

1. Mantener UTC persistente, avance monotónico y marca máxima como en INV-04.4. Detectar retroceso al recuperar y suspender admisiones hasta verificar tiempo. Un salto hacia delante consume margen. No afirmar que pueda detectarse toda manipulación entre procesos.
2. Propagar obligatoriedad a las dependencias, detectar ciclos, ordenar candidatos listos por criticidad y vencimiento. Bloquear complementarios que consuman la reserva del núcleo.
3. Revalidar al reservar, tras esperas y antes del envío. Acotar inicialización, catálogo, OAuth, red y reintentos por el tiempo restante. Diseñar supervisión del proceso y señal de drenaje. No confiar en cancelar una tarea para confirmar cancelación remota.
4. Cuando deje de caber trabajo nuevo, congelar la muestra autorizada ya confirmada. Guardar inventario de pendientes con causa, alcance y presupuesto. Cerrar red tan pronto sea posible. Conservar tiempo para terminar el cálculo permitido y su informe.
5. Reabrir el mismo run solo dentro del plazo original. Una operación nueva, si se autoriza, referencia el plan anterior y hereda la contabilidad global. Trasladar solo pendientes sin envío, reevaluar vencimientos de datos y dependencias. Conciliar por separado fallidos, inciertos y reintentos.

## Estado de entrega

Separar ejecución, cobertura obligatoria y suficiencia. Completa exige todos los obligatorios, controles de calidad y reglas de suficiencia aprobadas satisfechas, manifiesto y cierre dentro del plazo. Indicar siempre complementarios omitidos. Si faltan obligatorios o quedan dependencias inciertas, entregar únicamente parcial identificado, si está permitido. Si el denominador, corte o procedencia no son demostrables, declarar la métrica no calculable. Al vencer D, prohibir continuación automática y registrar vencimiento, aunque posteriormente se recupere el archivo.

## Mediciones pendientes

Registrar tiempos de pared y CPU por etapa, volumen, número de participantes y partidos, concurrencia, bytes, esperas de cuota, autenticación y renovación, reintentos, cola SQLite, confirmación, memoria, recuperación y cierre. Estimar colas por tamaño con repeticiones e intervalos de variación. Comparar procesamiento posterior e incremental midiendo el tiempo hasta entrega verificable. Una demora arbitraria del sistema operativo puede impedir el cierre físico. El cumplimiento integral sigue pendiente de prueba. Ninguna partición 15/30/45/55 se adopta como regla.
