# Pruebas históricas 01–06 — índice de resultados
Versión 0.1.0 candidata. Fuente: seis informes DOCX aportados en la conversación. No se incluyen tablas de datos deportivos reales ni se autoriza su almacenamiento o reutilización operativa. Los informes originales siguen siendo fuentes externas a este paquete; se registran sus hashes.

| Prueba | Resultado | Limitación |
|---|---|---|
| 01 | 15/15 encuentros, ocho campos por partido; getTeamPerformance y getMatchDetails | No valida exactitud externa. |
| 02 | 10/10 titularidades, remates, faltas, pases y posición; sin sustitutos | No valida exactitud externa ni todos los mercados. |
| 03 | 31 participantes, estadísticas colectivas por período; getMatchDetails + getLineups | No todos los campos individuales disponibles; alineaciones requieren llamada separada. |
| 04 | 30 encuentros identificados, 22 titulares, 31 filas colectivas (dos detalladas), 31 individuales, 8/22 con historial, 0/22 con diez titularidades | Extracción parcial; límite de llamadas reportado, causa exacta no acreditada. |
| 05 | 10/10 encuentros, cinco lotes, 20/20 llamadas principales, 20 filas colectivas | 315 registros individuales no persistidos; llamadas adicionales fuera de bitácora principal. |
| 06 | Primer encuentro, 31 participantes devueltos, cero transferidos/persistidos | Detenida antes del segundo; puente ChatGPT-Python no demostrado, no prueba imposibilidad. |

No confundir estos identificadores con PT-01–06 de INV-04.2. No se repitieron las pruebas.

## Fuentes originales identificadas
- `Consulta 1 tottenham.docx` — SHA-256 `65f325830c98552d3fa149c79d2e2ce1493c67a6296e5c13d377e9ea7c260539`. Informe consultado; protocolo autónomo y acta original pendientes de recuperar.
- `Consulta 2 Vinicius.docx` — SHA-256 `1ca24fdbe48c6356730d6dec7d171b6a6b7a00fe762ac12f9c491492677abfb4`. Informe consultado; protocolo autónomo y acta original pendientes de recuperar.
- `Consulta 3.docx` — SHA-256 `97e5222b6dcea62892467eb6cbdd564da60dc3f9e420075f4753ff7704b0c2c2`. Informe consultado; protocolo autónomo y acta original pendientes de recuperar.
- `Consulta 4.docx` — SHA-256 `646c88da76aa3b963e5d74932cb6b552e1c7ab9ef2878bf62997b0a47909142c`. Informe consultado; protocolo autónomo y acta original pendientes de recuperar.
- `Consulta 5.docx` — SHA-256 `a61b65ac17ebc59c66981b016a06221c87375e7d8910deec38a5c251669c6e6e`. Informe consultado; protocolo autónomo y acta original pendientes de recuperar.
- `Consulta 6.docx` — SHA-256 `f1b29fd41a778041173530d8d62e57bbab5bb0229bf8fca9ae298f6b0e7389d0`. Informe consultado; protocolo autónomo y acta original pendientes de recuperar.
