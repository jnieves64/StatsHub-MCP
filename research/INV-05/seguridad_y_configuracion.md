# Configuración y operación local propuestas

## Separación de ámbitos

- Código y configuración de ejemplo sin valores sensibles bajo control de versiones. Proponer un archivo local de ajustes no secretos por perfil, validado al arrancar, con versión, proveedor, origen permitido, rutas, tiempo máximo, concurrencia, permisos y referencia opaca de cuenta. Errores de tipo, perfiles desconocidos o políticas vencidas bloquean la red. La CLI puede restringir límites, nunca elevarlos unilateralmente.
- Datos, registros, cuarentena y copias en rutas de usuario con permisos mínimos, separadas del repositorio y de secretos. No incluir rutas privadas en informes compartibles. El .gitignore actual excluye .env, carpetas de secretos, bases y algunos JSON, pero no toda respuesta o exportación. Prever exclusiones de archivos auxiliares SQLite, capturas, volcados y configuraciones locales. Verificar el contenido antes de cualquier futura publicación. No se modificó .gitignore.
- Tokens y registro sensible solo en memoria inicialmente. Si se necesita continuidad, evaluar un almacén del sistema operativo vinculado al usuario y autorizado, sin crear otra suscripción. No persistir secretos en SQLite de datos, configuración plana, línea de comandos, variables registradas ni copias. Si no existe custodia aprobada, requerir autorización interactiva futura y no improvisar almacenamiento.

## OAuth y diagnóstico

Separar los manejadores HTTP OAuth de las capturas MCP mediante listas positivas de método, destino y tipo. Validar destino TLS y callback local, correlación state, PKCE y emisor según soporte del SDK. No relajar el origen fijo para admitir nuevos proveedores. Versionar su perfil. Suspender si el SDK inicia descubrimiento, registro o renovación sin presupuesto o autorización. No registrar URL de autorización, query del callback, código, verificador, tokens, cookies, cabeceras completas, cuerpo OAuth o excepciones sin filtrar. Mantener eventos con IDs opacos, tipo, código, duración y causa saneada.

## Recuperación y ciclo de vida

Si se autorizan respaldos, generar copias coherentes por base con escritura en pausa o protocolo de instantánea coordinada. Guardar identificador común, marcas de eventos pendientes, huellas, versión de esquema y permisos de retención. Protegerlas al mismo nivel que el original. Restaurar primero sin red, validar integridad, claves y huellas, aplicar bajas pendientes, reconciliar intentos y saldo externo, y solo entonces liberar la operación. Un respaldo antiguo nunca restituye automáticamente presupuesto.

Cuarentena con permisos restringidos, motivo e identificador. Evitar reprocesar archivos sospechosos o reconstruirlos con texto generado. Si no se permite conservarlos, aplicar el procedimiento de eliminación autorizado. Versionar por separado aplicación, dependencias, esquema, política, catálogo y mapeo. Probar migraciones en copia permitida, registrar reversibilidad y no operar con una versión incompatible.

## Operación futura

Se propone CLI local con acciones de validación sin red, planificación, ejecución autorizada, estado, reanudación, conciliación y exportación local. Salida diferenciada para completo, parcial, bloqueado y fallo. El operador debe poder revisar un plan sin iniciar OAuth. El código 0 de una prueba no significa que toda extracción haya terminado.

Comandos actuales de inspección local desde PowerShell, independientes de Codex. El primero fija la raíz, el segundo identifica Python y el tercero consulta esta investigación.

```powershell
Set-Location 'C:\Users\pc\StatsHub-MCP'
.\.venv\Scripts\python.exe -B -V
Get-Content .\research\INV-05\resultados.json -Raw -Encoding UTF8 | ConvertFrom-Json
```

La futura entrada de operación debe invocarse con ese intérprete y sin activar el entorno. No existe todavía un comando de producto para la extracción. No utilizar main.py como validación sin red.
