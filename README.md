# Ginkgo Academic

Portal de estudio en español. GitHub Pages aloja el material didáctico público; los archivos de origen se conservan en su ubicación privada.

## Arquitectura modular (etapa 3)

Las páginas de producción se generan desde archivos fuente organizados. No es necesario instalar dependencias ni configurar un servidor. GitHub Pages continúa sirviendo los mismos HTML estáticos.

- `src/paginas.json`: registro de páginas y sus rutas de publicación.
- `src/inicio/`: secciones, estilos y scripts del portal principal.
- `src/templates/curso.html`: estructura común para los cursos.
- `src/templates/unit-viewer.html` y `document-card.html`: componentes reutilizables para los PDF originales.
- `src/cursos/tcm/`: unidades, lecciones individuales, secciones, estilos y scripts separados.
- `src/cursos/tcm/datos/documentos.json`: catálogo único de documentos y orden de PDF por unidad. Desde este catálogo se generan los visores y las fichas de biblioteca; conserva únicamente referencias a Drive, no archivos de libros ni copias.
- `scripts/build.py`: generador local, con Python 3.9 o posterior, sin librerías externas.

### Edición y comprobación

1. Editar los archivos fuente en `src/` (no el HTML publicado directamente).
2. Ejecutar `python scripts/build.py` desde la raíz para regenerar las páginas; `python scripts/build.py --page tcm` genera solo TCM.
3. Ejecutar `python scripts/build.py --check` para verificar que las páginas coinciden exactamente con sus fuentes, y `python scripts/test_build.py` para probar la generación y el catálogo.
4. Revisar cambios en Git antes de publicar el código fuente y los archivos generados en el mismo commit.

Para agregar un curso, consultar [`src/templates/GUIA.md`](src/templates/GUIA.md). No se ha activado la sincronización automática ni cambiado el origen de publicación.

## Estructura publicada

- `cursos/metodos-estadisticos/index.html`: AL4046, edición de estudio basada en el sílabo 2024-I y materiales archivados en la carpeta 2025-I. 8 capítulos, 15 lecciones, 28 PDF de clase y 8 herramientas estadísticas. Fuentes en `src/cursos/metodos-estadisticos/`; se excluyen libros, artículos completos y archivos de procedencia o privacidad no verificada.

- `index.html`: inicio y catálogo de cursos.
- `cursos/tcm/index.html`: curso piloto AL4044, edición 2026-II. Contiene 5 unidades oficiales, 10 lecciones originales, prácticas orientativas y 7 calculadoras.
- Nuevos cursos: `cursos/<identificador>/index.html`. Mantener enlaces relativos para GitHub Pages y usar la interfaz y navegación del curso piloto como referencia.

## Actualización por semestre

1. Revisar el nuevo sílabo y el material disponible en la carpeta privada del curso. Comparar con la edición anterior; registrar temas añadidos, retirados o modificados.
2. Conservar la edición anterior si se requiere archivo histórico; no sobreescribir documentos originales ni modificar sus permisos.
3. Redactar o actualizar notas propias, ejercicios con datos ilustrativos identificados y referencias. Mantener la correspondencia entre las unidades y el sílabo; separar fechas orientativas de fechas confirmadas.
4. Comprobar fórmulas, unidades, hipótesis, casos fuera de rango e interacciones. No afirmar que un documento fue revisado cuando solo se identificó por su nombre.
5. Actualizar las cifras y accesos del catálogo de inicio y la etiqueta del semestre; revisar en pantalla pequeña y grande. Confirmar el commit y comprobar el despliegue de GitHub Pages.

## Privacidad

El repositorio es público. No incluir credenciales, identificadores de acceso privado, datos de estudiantes, notas individuales, archivos de Moodle ni documentos de terceros sin permiso de publicación. El progreso se almacena en el navegador; no se sincroniza entre dispositivos. Actualmente las actualizaciones son realizadas a petición del usuario y no existe sincronización automática con Moodle o Drive.

## Historial

- Etapa 3: separación de archivos fuente y generación estática, preservando el HTML publicado.

- 2026-II: primera edición de TCM con teoría, prácticas orientativas y cálculos de ejemplo.

Para comprobar las funciones de Métodos Estadísticos con Node.js (opcional): `node scripts/test_metodos_estadisticos.js`.
