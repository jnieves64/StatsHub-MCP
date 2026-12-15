# Núcleo Python local por capas

Candidato para revisión. Una aplicación modular en un equipo Windows, invocable desde PowerShell. Un proceso operativo puede coordinar tareas asíncronas. Varios procesos deben compartir el mismo control de cuota. No se requiere un proceso servidor permanente. Los nombres de contratos son conceptuales.

```mermaid
flowchart TD
  UI["L9 Operación CLI"] --> CFG["L1 Políticas y configuración"]
  UI --> ORQ["L3 Plan y extracción"]
  ORQ --> Q["L4 Admisión global"]
  ORQ --> AD["L2 Adaptador MCP"]
  AD --> Q
  ORQ --> RAW["L5 Archivo original"]
  UI --> N["L6 Normalización"]
  N --> RAW
  UI --> A["L7 Estadística"]
  A --> N
  UI --> R["L8 Resultados locales"]
  R --> A
```

Las flechas representan uso de contratos, no importaciones de implementaciones. L9 ensambla adaptadores, almacenes y reloj, inicia el plazo antes de autenticar y decide qué etapa ejecutar o reanudar. Todos los módulos pueden consumir valores inmutables de L1 y tipos comunes sin importar L9. Los sucesos se devuelven al llamador. Ninguna capa inferior invoca a su orquestador. L4 y L5 intercambian referencias mediante el orquestador, sin dependencia mutua.

| Capa | Entrada y salida | Límites |
|---|---|---|
| L1 Configuración | Archivo local sin secretos y permisos fechados → política efectiva con huella | Verifica consistencia y deniega usos desconocidos. No abre red. |
| L2 Integración | Descriptor, argumentos y autorización de intento → captura, modelo o error clasificado | Posee SDK, OAuth y sesiones. Consulta L4 para operaciones auxiliares sin volver a cobrar el intento. |
| L3 Extracción | Necesidad, dependencias y plazo → plan con resultados por trabajo | Valida ciclos, preserva prioridades y exige permiso L4 antes de L2. Escribe por L5. |
| L4 Consumo | Ámbito, coste máximo y ventana → permiso único o motivo de rechazo | Unifica procesos. No conoce estadísticas ni guarda secretos. |
| L5 Persistencia | Sobre de respuesta autorizado → referencia verificable y estado | Conserva evidencias. No interpreta métricas. |
| L6 Normalización | Referencias y versión de mapeo → observaciones tipadas y rechazos | Adaptadores de significado por fuente. No accede a MCP. |
| L7 Estadística | Instantánea, reglas y corte → resultado y cobertura | Pura respecto a red y autenticación. No dispara extracciones. |
| L8 Resultados | Resultado y permiso de salida → manifiesto y artefacto local | No reclasifica estados ni publica externamente. |
| L9 Operación | Acción explícita → estado agregado, incidencias y rutas | Nunca deriva permisos de un éxito anterior. |

## Integración de v0.1.1

1. Mantener la entrada de diagnóstico separada. En la fase de implementación, factorizar su construcción de cliente HTTP autenticado en una fábrica inyectable. Alinear versión declarada en OAuth y versión efectiva. Reutilizar comprobaciones de retorno local, state y S256. No copiar el valor fijo de cero consultas ni iniciar un registro al importar.
2. El adaptador específico resuelve origen, recurso, permisos mínimos, registro permitido, metadatos y reglas de errores. El SDK administra el flujo autorizado. Una única renovación por ámbito, coordinada entre procesos, debe evitar carreras de rotación. Si no se puede renovar, detener envíos y preservar estados. Recibir refresh token en INV-03 no prueba este circuito.
3. Abrir Streamable HTTP y ClientSession, inicializar y enumerar con next_cursor hasta agotamiento o límite autorizado. Rechazar cursores repetidos. Guardar, si está permitido, versión negociada, nombre exacto, esquemas y huella del catálogo. Comparar lectura, argumentos y resultado con lista permitida. Cambio incompatible o anotación ambigua implica pausa. No depender de que sigan existiendo 30 herramientas.
4. Proponer una sesión reutilizable por trabajador, con concurrencia configurable. El operador autoriza la configuración de cada fase. Una sesión por intento sigue como referencia. Separar UUID de trabajo, intento e ID JSON-RPC por sesión. La correlación es local, sin exigir que el proveedor devuelva UUID ni acepte cabeceras de prueba.
5. Capturar exclusivamente respuestas de herramientas en el transporte antes de serializar el modelo. Validar correspondencia de identificador y esquema. En SSE distinguir flujo, evento y sobre. No activar esa ruta si el capturador no demuestra integridad. No atribuir identidad de bytes al modelo SDK.
6. Diferenciar isError, error JSON-RPC, transporte, autorización, cuota y contenido inválido. Una desconexión tras posible envío deja estado incierto. Reconectar para trabajos nuevos si hay autorización, margen y cuota. No trasladar al proveedor el significado sintético del 404. Solo reintentar lecturas expresamente autorizadas con fallo recuperable confirmado, permiso nuevo, espera y tope. Tratar Retry-After en segundos o fecha HTTP como mínimo y compartir la pausa.
7. Detener admisión, drenar dentro del plazo, confirmar lo recuperable, registrar incertidumbre, cerrar sesión, HTTP y callback. La cancelación local no prueba cancelación remota.

## Frontera de proveedor

Son genéricos los identificadores, reloj, control transaccional, archivo, versiones, calidad y estadística. Son específicos los metadatos OAuth, transporte concreto, catálogo admitido, mapeo de identidad y medidas, reglas comerciales, errores y permisos. Una segunda fuente debe aportar esas implementaciones y sus pruebas de contrato. No fusionar identidades entre fuentes por coincidencia de nombre.
