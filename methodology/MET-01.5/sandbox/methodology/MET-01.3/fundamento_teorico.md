# Estadística descriptiva y diagnóstico

## Muestra y dominios
La clave de identidad combina entidad, encuentro, variable, unidad, periodo, versión, modalidad, fuente y revisión. Una muestra solo admite un contexto común entre encuentros. Un registro reglamentario y una mitad del mismo encuentro se solapan. Las mitades distintas también se separan por contexto. El eje de aparición usa índices enteros. El calendario usa días ordinales. Se exige incremento unitario para ventanas completas, pendiente y autocorrelación. Los huecos se señalan sin comprimirlos. Cada intervalo de comparación es semiabierto. La diferencia absoluta se expresa en unidades originales como reciente menos anterior y conserva el signo.

La fila solicitada se representa incluso para ABSENT. Disponibles excluye ABSENT. Elegibles excluye además NOT_APPLICABLE. NULL e INVALID se conservan como registros disponibles sin valor utilizable. Válidas incluye OBSERVED y ZERO. El vector de reconciliación sigue el orden OBSERVED, ZERO, NULL, ABSENT, NOT_APPLICABLE, INVALID. Una contradicción de dominio en una fila declarada válida bloquea la muestra. Los denominadores vacíos dan NOT_APPLICABLE. La validación de identidad precede al perfil. Las funciones aritméticas de bajo nivel reciben series previamente validadas. La matriz expresa elegibilidad de al menos un procedimiento por familia, sujeta a las condiciones del catálogo. Una categoría admite moda. Un instante admite frecuencias por periodo con reloj declarado.

## Procedimientos
SS es la suma de cuadrados centrados. Los momentos se calculan con fracciones para evitar cancelación por traslación. Para raíces cuadradas del CV y de la asimetría se comprueba primero si numerador y denominador son cuadrados perfectos. Los demás radicales se comparan con tolerancias de 1e-12. Los porcentajes de recorte y posiciones de cuantiles se leen según su escritura decimal. Los tipos 7 y 8 interpolan entre estadísticas de orden con índice inicial 1 y saturan en los extremos. Q-EMP conserva soporte discreto. Una muestra con frecuencias iguales tiene tantas modas como valores distintos. Los extremos de Tukey quedan en la muestra.

Las frecuencias de cumplimiento se informan en orden >, ≥, =, ≤, <. La región cerrada predeterminada de DG-02 es [0,1]. Los seis resultados de exposición son media de eventos, minutos totales y medios, R90 acumulado, R90 simple y eventos totales. Las referencias usan minutos estrictamente positivos. La exposición nula bloquea la intensidad conjunta y conserva los pares. La media de intensidades pondera jugadores por igual y la acumulada pondera minutos.

## Diagnóstico
El ejemplo FD-01 usa un jugador sintético, seis encuentros, 90 minutos cada uno, grupos A y B de tres encuentros consecutivos. DG-07 compara mitades de igual tamaño y omite el centro si n es impar. DG-10 compara medias del segundo y primer grupo ordenados por etiqueta. DG-08 usa retardo uno. DG-09 contrasta la media con la winsorizada al 10%. Estas diferencias son descriptivas. HYPOTHESIS queda reservado para hipótesis explícitas de investigación. El módulo no emite predicciones ni una puntuación agregada.

## Alcance del catálogo
Se agrupan masa y frecuencia relativa, las cinco comparaciones y las tres funciones móviles en entradas parametrizadas. Las dimensiones se detallan fuera del catálogo de procedimientos. No se recibió una lista conceptual numerada más fina que las diez familias y las convenciones del protocolo. No puede contrastarse un recuento histórico adicional.

