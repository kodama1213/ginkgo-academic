# Incorporar un curso nuevo sin alterar TCM

El generador utiliza rutas relativas a la raíz de fuentes de cada página, definidas en src/paginas.json. La plantilla curso.html incluye cinco archivos: cabecera.html, marco.html, secciones.html, pie.html y scripts.html.

1. Crear src/cursos/<identificador>/ con estos cinco archivos. Usar el curso TCM como guía de estructura visual; no copiar su catálogo ni sus apuntes. Las rutas internas de enlaces dependen de la ubicación del archivo de salida.
2. Agregar carpetas estilos, scripts, unidades, lecciones y secciones según el contenido. Las inclusiones se expresan como tokens @@INCLUDE:ruta-relativa@@. El generador los resuelve recursivamente sin añadir espacios ni saltos.
3. Si el curso usa documentos incrustados, crear datos/documentos.json con documents (id de Drive, group, topic, topic_label, title, type) y unit_order (IDs ordenados por unidad). Los PDF generales como un sílabo pueden quedar sin unidad (topic: general). Los tokens @@DATA:cards@@, @@DATA:count@@, @@DATA:unit_viewer:1@@ y @@DATA:topic_count:tema@@ generan la biblioteca y los visores. El campo catalog en paginas.json activa esta funcionalidad. Incluir en los estilos y scripts del nuevo curso los módulos del visor y de la biblioteca necesarios; no es obligatorio incorporar calculadoras de TCM.
4. Registrar la página nueva en src/paginas.json: identificador, raíz de fuentes, plantilla src/templates/curso.html, salida cursos/<identificador>/index.html y catálogo si aplica.
5. Vincular el curso en src/inicio/secciones/cursos.html y verificar el enlace tras compilar.
6. Ejecutar python scripts/build.py y python scripts/build.py --check. Revisar los archivos de salida, índices, enlaces y pruebas de cálculos antes de publicar.

Para agregar un PDF a una unidad existente, editar solamente el catálogo de ese curso: añadir la ficha y el ID al orden de PDF de la unidad. No cambiar permisos de Drive desde el generador, ni añadir libros comerciales completos. Las fichas bibliográficas permanecen en el tema que corresponde.

El proyecto sigue siendo estático: el progreso se guarda en cada navegador. No se necesita una base de datos, API, servicio de autenticación ni instalación de paquetes.
