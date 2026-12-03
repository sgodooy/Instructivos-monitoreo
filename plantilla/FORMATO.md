# Formato de los instructivos del área de Recurso Hídrico

Plantilla tomada del *Instructivo técnico de operación · Monitoreo hidrometeorológico en bocatoma*. Esta carpeta guarda sus estilos, numeración, márgenes y encabezado, sin el contenido ni las imágenes de ese documento. `generadores/formato.py` la usa para armar todos los documentos del repositorio. Para hacer un documento nuevo con el mismo formato, se crea un script en `generadores/` con su función `contenido(d)` y se llama a `construir(contenido, salida, titulo, subtitulo, encabezado)`; `propuesta_piloto.py` es el ejemplo más corto.

## Página

- Carta (21,59 × 27,94 cm), márgenes de 2,5 cm arriba y abajo y 3 cm a los lados.
- Encabezado en todas las páginas, alineado a la derecha, gris (#404040), 8 pt, con una línea gris debajo: «Instructivo técnico de operación · [tema] · Recurso Hídrico, Aguas de Manizales».
- Letra Arial. Cuerpo de 11 pt, justificado, en negro.

## Estructura

1. Título centrado en negrita de 15 pt: «INSTRUCTIVO TÉCNICO DE OPERACIÓN».
2. Subtítulo centrado en negrita de 12 pt con el tema.
3. Numerales en mayúsculas con numeración automática (estilo `Subtitulo`): OBJETIVO, ALCANCE, RESPONSABLES, DEFINICIONES, MATERIALES Y EQUIPOS, SEGURIDAD EN CAMPO, el formato de registro, los PROCEDIMIENTOS, la labor de mantenimiento y REFERENCIAS.
4. Subnumerales 8.1, 8.2… (estilo `Subtitulo2`) y 8.4.1… (estilo `Subtítulo 3`).
5. Anexos al final: «ANEXO A.  TÍTULO EN MAYÚSCULAS» en negrita, con subtítulos en negrita gris de 10,5 pt.

## Bloques

- **Responsables:** viñetas con el rol en negrita seguido de dos puntos.
- **Definiciones:** un párrafo por término, en orden alfabético, con el término en negrita seguido de dos puntos.
- **Cada procedimiento:** «**Objetivo:**», «**Frecuencia:**» y «**Pasos operativos:**», seguidos de una lista numerada que empieza en 1. Al final pueden ir «**Recomendaciones adicionales para…:**» en viñetas.
- **Recuadros:** una tabla de una celda con fondo gris claro (#F2F2F2) y borde gris. Empiezan por «**Importante:**» (advertencias) o «**Criterio técnico:**» (justificación con cita).
- **Tablas:** encabezado con fondo gris (#D9D9D9) en negrita, texto de 10 pt, bordes grises y dos columnas de 6 y 9,6 cm cuando son «Elemento / Uso» o «Campo / Qué se anota».
- **Figuras:** imagen centrada; debajo, la leyenda centrada en 9 pt con «**Figura N.**» en negrita.
- **Referencias:** formato APA, con sangría francesa de 1,25 cm, enlace azul subrayado y citas en el texto como (Autor, año).
- **Escritura:** frases claras para el guardabosque, sin jerga, con numerales cruzados («numeral 8.2, paso 4»).
