# Fuentes y límites de evidencia

Consulta local del 14 de diciembre de 2026, Bogotá. Sin consultas externas. No se verificaron documentación comercial, términos del proveedor, tarifas, disponibilidad actual, asesoramiento jurídico ni comportamiento de otras versiones del SDK.

| Fuente | Uso y limitación |
|---|---|
| INV-03, antecedente aportado por el usuario, [cliente](../../src/client.py), [autenticación](../../src/auth.py), [callback](../../src/callback_server.py), [almacenamiento](../../src/storage.py) | Autenticación y sesión reales históricas. Se inspeccionó código. No había un expediente INV-03 separado bajo research. No se repitió conexión. |
| [Auditoría INV-04.1](../INV-04.1/informe_tecnico.md) y [resultados](../INV-04.1/resultados.json) | Entorno, diagnóstico, catálogo declarado y restricciones de la versión estable. |
| [Informe INV-04.2](../INV-04.2/informe_tecnico.md), [banco](../INV-04.2/scripts/banco.py), [resultados](../INV-04.2/resultados.json) | Igualdad semántica, JSON y cuerpos del simulador. |
| [Informe INV-04.3](../INV-04.3/informe_tecnico.md), [arquitectura](../INV-04.3/arquitectura.md), [resultados](../INV-04.3/resultados.json), [almacén](../INV-04.3/src/store.py) | Estados inciertos, transacciones, parches y reanudación. |
| [Informe INV-04.4](../INV-04.4/informe_tecnico.md), [arquitectura](../INV-04.4/arquitectura.md), [resultados](../INV-04.4/resultados.json), [motor](../INV-04.4/src/motor.py), [tiempo](../INV-04.4/src/timing.py) | Sesiones, concurrencia, límites, reloj y resultados físicos y virtuales de referencia. |
| [Traspaso](../INV-04.4/evidencias/run-1797298216066114700/next-window/proof.json) y [regresión](../INV-04.4/evidencias/regression.json) | Evidencia de pendientes seleccionados y baterías previas. No demuestra cuota compartida entre procesos. |

El resto son propuestas razonadas para este proyecto. Los documentos de diseño no describen derechos de almacenamiento, capacidades garantizadas ni nombres de campos reales del proveedor.
