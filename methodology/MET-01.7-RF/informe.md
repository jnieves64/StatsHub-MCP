# MET-01.7. Revisi?n focalizada

**Dictamen PARTIAL.** Los seis contrastes RF-MI01 a RF-MI06 cumplen las expectativas obligatorias. El conjunto congelado registra 19/20 variantes y controles satisfactorios. La expectativa adicional compatible.keeper solicitaba EMIT con m?nimo 1 y cero observaciones v?lidas. La salida fue OBSERVED, 1/2, ABSTAIN. Se conserva el contraste fallido. Con dos observaciones v?lidas la misma proporci?n produce EMIT. La auditor?a debe resolver la discrepancia del control.

| ?rea | Resultado efectivo |
|---|---|
| R01 | Se rechazaron las siete contradicciones de identidad en la combinaci?n y el equipo incompatible en la exposici?n. Se conservaron 7/2 y 5/2 para las entradas compatibles. |
| R02 | Al excluir el total futuro de M1 antes de validar su valor qued? M2, cuota 1/5 y n=1. Los modelos futuros OFF-11 y OFF-12 dieron INCOMPLETE y ABSTAIN. Los acreditados dieron 10/3. |
| R03 | La falta de base de GK-06 impidi? la estimaci?n condicional. Con base acreditada se obtuvo 1/2. El escenario independiente con muestra ausente produjo 189/100 y ABSTAIN por suficiencia. |

Los cinco modelos conservan sus f?rmulas. El adaptador comprueba identidades expl?citas, disponibilidad del total mediante total_available o total_scope.available, disponibilidad del modelo y base de proporci?n documentada en basis. Los destinos de las combinaciones siguen los contratos hist?ricos. La demostraci?n declara la disponibilidad propia de los totales.

Se ejecutaron las 71 entradas hist?ricas de MET-01.7 con las expectativas originales. En 59 casos el contraste fue satisfactorio. Doce entradas carec?an de la disponibilidad espec?fica que ahora exige R02. En una serie sint?tica separada se acreditaron las fechas de totales y modelos manteniendo todas las expectativas matem?ticas y pasaron 71/71. Las entradas originales y sus diferencias figuran en proceso_A.json. Las cuatro mutaciones hist?ricas focalizadas y las cinco mutaciones correctivas fueron detectadas. Las salidas de los dos procesos son id?nticas byte a byte.

antes.json conserva el contraste contra el motor original. despues.json y replica.json corresponden a la primera revisi?n. Los procesos A y B contienen la versi?n final. El primer recorrido de regresi?n se interrumpi? cuando el comparador racional hist?rico recibi? INCOMPLETE. El ejecutor registra ahora esa discrepancia por caso y contin?a. incidencias_detectores.json registra el ajuste de instrumentaci?n. El inventario original se contrast? con el manifiesto y el acta hist?ricos. La validaci?n abarca ?nicamente datos sint?ticos. Se conservan el PASS experimental original y el PARTIAL de auditor?a comunicado por la direcci?n.

## Reproducci?n

Desde el directorio extra?do, ejecutar con Python local y biblioteca est?ndar.

```powershell
py -B comprobar.py
py -B regresion.py
py -B demo/demo.py
```

La ausencia de marcas de tiempo independientes impide recuperar algunos resultados hist?ricos con entradas literales. El registro de integridad cubre los miembros del manifiesto hist?rico, el manifiesto y el ZIP. La carpeta temporal hist?rica con acceso denegado queda fuera de esa acreditaci?n. El paquete queda disponible para auditor?a independiente.