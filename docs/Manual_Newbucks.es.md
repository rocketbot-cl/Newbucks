



# Newbucks
  
Gestiona facturas electrónicas, proveedores y pagos, y sincronizá con la DIAN desde Newbucks.  

*Read this in other languages: [English](Manual_Newbucks.md), [Português](Manual_Newbucks.pr.md), [Español](Manual_Newbucks.es.md)*
  
![banner](imgs/Banner_Newbucks.png o jpg)
## Como instalar este módulo
  
Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.  


## Descripción de los comandos

### Conectar a Newbucks
  
Este comando te permite conectarte a Newbucks indicando tu API Key y User ID.
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|API Key de Newbucks|Clave de API de Newbucks utilizada para la conexión.|nb_...|
|User ID|ID del usuario en Newbucks.|00000000-0000-4000-a000-000000000000|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta de la conexión. Por defecto 60 (1 min). Si se supera, el comando lanza un error.|60|
|Asignar resultado a variable|Nombre de la variable donde se asignará el resultado de la ejecución del comando.|result|

### Listar Facturas
  
Obtener una lista de facturas desde Newbucks
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|ID del tenant.|00000000-0000-4000-a000-000000000000|
|Búsqueda|Texto a buscar en las facturas|Búsqueda|
|Año|Filtrar por año, ej 2026|2026|
|Proveedor|Filtrar por proveedor|Proveedor|
|Tipo|Filtrar por tipo de factura|Tipo|
|Enviada|Filtrar por estado de envío|Seleccionar enviada|
|Límite|Cantidad máxima de facturas a devolver|50|
|Desde|Cantidad de facturas a saltear (paginación)|0|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 60 (1 min). Si se supera, el comando lanza un error.|60|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|result|

### Listar Proveedores
  
Listar los proveedores de un tenant
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|El ID del tenant del que se listarán los proveedores|00000000-0000-4000-a000-000000000000|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 60 (1 min). Si se supera, el comando lanza un error.|60|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|result|

### Subir Factura
  
Subir una factura al sistema
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|El ID del tenant que recibirá la factura|00000000-0000-4000-a000-000000000000|
|Ruta del archivo|Ruta del archivo ZIP a subir|C:/facturas/factura.zip|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 300 (5 min). Si se supera, el comando lanza un error.|300|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|result|

### Obtener una Factura
  
Obtener una factura del sistema
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|El ID del tenant que posee la factura|00000000-0000-4000-a000-000000000000|
|ID de la Factura|El ID de la factura a obtener|ID de la Factura|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 60 (1 min). Si se supera, el comando lanza un error.|60|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|result|

### Listar Facturas Pendientes
  
Listar todas las facturas pendientes
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|El ID del tenant del que se listarán las facturas por pagar|00000000-0000-4000-a000-000000000000|
|Incluir pagadas|Incluir también las facturas que ya están pagadas|False|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 60 (1 min). Si se supera, el comando lanza un error.|60|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|result|

### Marcar factura como pagada
  
Marcar una factura como pagada
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|El ID del tenant que posee la factura|00000000-0000-4000-a000-000000000000|
|ID de la factura|El ID de la factura que se marcará como pagada|ID de la factura|
|Monto pagado|Monto que se registra como pagado. Si coincide con el total, la factura queda en estado pagada y con saldo 0.|119000.50|
|Fecha de pago|Fecha del pago (AAAA-MM-DD). Si se deja vacío, se usa la fecha actual|2026-10-30|
|Método de pago|Código con el que se pagó la factura (ej 10 efectivo, 31 transferencia, 42 consignación). Opcional si lo dejás vacío se usa 42. Reemplaza el método que traía la factura.|42|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 300 (5 min). Si se supera, el comando lanza un error.|300|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|result|

### Resumen y estadísticas
  
Obtener el resumen y las estadísticas de facturas de un tenant
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|El ID del tenant del que se obtiene el resumen|00000000-0000-4000-a000-000000000000|
|Período|Período del resumen (opcional)|Período|
|Fecha de evaluación|Fecha de evaluación, ej 2026-10-01 (opcional)|2026-10-01|
|Fecha de comparación|Fecha de comparación, ej 2026-09-01 (opcional)|2026-09-01|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 60 (1 min). Si se supera, el comando lanza un error.|60|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|result|

### Estado de integración ERP
  
Consultar si un ERP (Siigo, Alegra, World Office o Loggro) está conectado
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|ID del tenant|El ID del tenant del que se consulta la integración|00000000-0000-4000-a000-000000000000|
|ERP|El ERP cuya conexión se quiere consultar|Siigo, Alegra, World Office, Loggro|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 60 (1 min). Si se supera, el comando lanza un error.|60|
|Asignar resultado a variable|Variable donde se almacenará el resultado. Ejemplo {"connected"false,"username"null}|result|

### Petición personalizada
  
Llamar a cualquier endpoint de la API de Newbucks
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Método|Método HTTP de la petición|GET, POST, PUT, PATCH, DELETE|
|ID del tenant|ID del tenant (opcional)|00000000-0000-4000-a000-000000000000|
|Ruta|Ruta del endpoint, sin la URL base|/invoices/stats|
|Query|Parámetros extra de la URL en formato JSON (opcional)|{"include_paid":"true"}|
|Body|Datos a enviar en formato JSON (opcional, no aplica a GET)|{"amount":119000}|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con Newbucks. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta. Por defecto 60 para GET y 300 para otros métodos. Si se supera, el comando lanza un error.|300|
|Asignar resultado a variable|Variable donde se almacenará la respuesta de la API|result|
