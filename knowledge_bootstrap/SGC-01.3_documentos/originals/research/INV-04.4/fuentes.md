# Fuentes de INV-04.4

Investigación local del 14 de diciembre de 2026 en Bogotá. Sin consultas de red externas. Los informes y fuentes de las fases anteriores son antecedentes del proyecto.

- [INV-04.1](../INV-04.1/informe_tecnico.md) y su inventario SHA-256. Se revisó también el patrón de sesión de [src/client.py](../../src/client.py).
- [INV-04.2](../INV-04.2/informe_tecnico.md), [banco](../INV-04.2/scripts/banco.py), fixtures y trazas locales de solicitudes.
- [INV-04.3](../INV-04.3/informe_tecnico.md), [arquitectura](../INV-04.3/arquitectura.md), módulos, DDL, batería y evidencia del simulador.
- Evidencia primaria nueva en [resultados.json](resultados.json) y en la carpeta indicada por run. Cada escenario contiene plan.json, motor.sqlite, audit.json, métricas y registros de servidor cuando se abrió una sesión. Las políticas de tiempo, carga y cuota son decisiones experimentales propias.
- Las regresiones usan solo copias locales. [Registro de regresión](evidencias/regression.json). No se consultaron fuentes del proveedor ni se utilizaron credenciales.
