# Contexto: monitoreo de parcelas de restauración

Resume qué existe, qué se decidió y qué falta. Sirve para retomar el trabajo en una conversación nueva. Última actualización: 3 de diciembre de 2026.

## Encargo y forma de trabajo

- La usuaria es practicante del área. Sus documentos son propuestas que entrega a su jefe inmediato; el control documental (código, versión, aprobaciones) se agrega cuando el área los aprueba e incorpora a sus procesos.
- Lo que se le pidió: el plan de monitoreo de lo ya sembrado. Está estructurado en los documentos actuales y falta ejecutarlo en campo.
- Lo que propone por iniciativa propia: un instructivo general que sirva para cualquier siembra o intervención, pasada o futura, sin tomar como referencia los parámetros de las siembras actuales.
- La Secretaría de Ambiente no ha pedido un reporte formal. En una visita sugirió tener un plan de monitoreo para «tener un número» y saber cómo van las siembras. El fin del monitoreo es poder responder con valores concretos a la Secretaría o a cualquier ente que pregunte por el estado y el impacto de la inversión.
- Los predios los compran el Infi, la Alcaldía o Aguas a particulares, para proteger fuentes hídricas; Aguas los administra.
- La usuaria puede pedir dentro de la empresa los documentos que el contratista ya entregó (diseños, informes, polígonos).
- Prefiere que se resuelva todo lo posible con la información disponible y que solo se pregunte lo indispensable, tanto a ella como a su jefe.

## Qué es oficial y qué es experimental

- **Oficial:** los documentos de `documentos/` (ver el README). El instructivo de monitoreo es técnico y genérico para cualquier predio; la ficha usa lenguaje sencillo para los guardabosques.
- **Experimental:** la app BitácoraCampo Plus, en el repositorio `sgodooy/app-guardabosques`. Los documentos de este repositorio no la mencionan. Sus cambios pendientes están en ese repositorio, en `docs/PENDIENTES_APP.md`.

## Cómo se regeneran los documentos

Ver el README. Después de generar cada .docx conviene validarlo, convertirlo a PDF y revisar sus páginas. El formato de la plantilla está descrito en `plantilla/FORMATO.md`.

## Datos del caso actual

- Predios Barcelona (código BR, 137,0 ha) y Playa Larga (PL, 136,1 ha): 273,1 ha en total, de las cuales unas **100 ha están sembradas**.
- La siembra de 2024 y la de 2025 están en predios distintos, una cohorte por predio (falta confirmar cuál es cuál), así que en este caso cada predio es un estrato. Hay una tercera siembra en curso en 2026. No se conocen las fechas exactas.
- La siembra es por nucleación. Lo que falta verificar en campo son las medidas de los núcleos (28 individuos, 2,5 m, unos 14 m de diámetro) y si dos núcleos caben en 25 × 50 m.
- Tipos de predios administrados: restaurados hace años por restauración activa; comprados hace poco con solo encerramiento (retiro de presiones) para proteger fajas y rondas hídricas; y predios con bocatomas, casas u otra infraestructura de la empresa. La usuaria consolida una tabla de predios (destinación, nombre, altitud o coordenadas, propietario, área).
- El polígono del área sembrada está pedido al contratista (shapefile). Si no llega, la usuaria lo dibuja sobre imagen satelital.
- El diseño de ejemplo en `diseno/parcelas-diseno.geojson` está trazado sobre los predios completos: 44 nodos y 41 parcelas, después de quitar P10 (bosque), P11 (carretera) y P35 (parche de bosque). Hay que regenerarlo sobre las 100 ha sembradas.
- La imagen de Esri de la zona es del 23 de enero de 2024 (WorldView-3, 0,31 m). En P06 y P27 se ven platos de siembra de 3 a 4 m separados unos 7 m, un patrón que no coincide con el diseño de núcleos.

## Lo que dicen las visitas de campo (transcripciones de noviembre de 2026, aún sin verificar)

- Visita de la Alcaldía con los contratistas (9 de noviembre): el cucharo (*Myrsine guianensis*) no sobrevivió; el corono (*Xylosma spiculifera*), la quimula (*Citharexylum subflavescens*) y robles de cerca de 1,10 m sí. El pajonal, la pantanera y la falsa poa compiten con las plántulas y se controlan con guadaña cada 3 o 4 meses. En 2024 los núcleos tenían 2 m entre ellos y 12 m de diámetro. La Alcaldía propuso indicadores de monitoreo e «individuos testigo por especie»: uno por especie en cada núcleo. También se propusieron viveros de transición en Barcelona (con nebulizador) y en la casa de Río Blanco humedal.
- Recorrido con un operario de siembra: sitúa la siembra en 2022-2023 con mantenimiento en 2024; 28 árboles por núcleo, unos 1.360 árboles por hectárea (usado para el presupuesto) y unos 42.000 árboles traídos para esos lotes; mortalidad alta por heladas; resiembras con material de rescate y de viveros locales (Torrecitos), después de lotes traídos de Cundinamarca (otra cordillera, otra procedencia genética). La densidad de 1.360/ha no coincide con la de 630/ha del diseño de núcleos; hay que confirmarla con los documentos del contrato. Cálculo (3 dic 2026, tresbolillo): 28 plantas a 2,5 m ocupan un círculo de unos 14 m; en 12 m caben 19 a 21 a 2,5 m (28 exigirían unos 2,15 m). Con 2 m entre bordes: núcleos de 14 m dan ≈ 1.260/ha y de 12 m ≈ 1.650/ha; 1.360/ha equivale a ≈ 49 núcleos/ha (centros a 14–15 m). Las 630/ha del diseño implican centros a 22,7 m.

## Decisiones vigentes

- **Parcelas:** permanentes de 25 × 50 m, ancladas a dos núcleos contiguos de una fila (56 individuos). Son medidas de diseño, por verificar en campo.
- **Selección de núcleos:** núcleo 1, el más cercano al nodo; núcleo 2, un vecino de fila elegido por sorteo.
- **Muestreo:** malla sistemática con arranque aleatorio. Los nodos fuera del marco (bosque, drenaje, vía) se quitan sin reemplazo; los inseguros se reemplazan solo desde una lista de reserva sorteada.
- **Tamaño de muestra:** 2 % mínimo (protocolo del jefe); se recomienda el 3 % y al menos 8 parcelas por estrato. Para 100 ha: 16 parcelas (2 %) o 24 (3 %).
- **Metas propuestas:** supervivencia ±8 puntos al 95 % (protocolo chileno de prendimiento, SNIFA) y altura ±20 % (Viani et al., 2018). Están pendientes de aprobación formal.
- **Estratos:** la cohorte de siembra; altitud, pendiente y exposición se usan como covariables.
- **Calendario:** rotativo por sectores (por ejemplo, uno distinto cada dos meses); cada sector siempre en los mismos meses. Frecuencia: línea base, semestral los dos primeros años y anual después.
- **Numeración e instalación:** por anillos, en sentido horario desde el individuo más cercano al norte. La hace el profesional con brújula al instalar la parcela; los guardabosques no tienen brújula, siguen el número de la estaca y reponen las estacas con el croquis.
- **Código del individuo:** `[predio]-P[parcela]-N[núcleo]-I[individuo]`, por ejemplo BR-P03-N01-I07.
- **Estados:** V, M, D (sin «no evaluable»). Posición: C, B, F. Fase: Ve, Fl, Fr, NO.
- **Vigor y daños:** vigor 1 a 3; daños de 0 a 4 con los cortes de ICP Forests (10, 25 y 60 %) para helada, mecánico y fitosanitario. Hojas comidas por invertebrados son daño fitosanitario; el ramoneo por vertebrados es daño mecánico.
- **Otras:** no se mide el diámetro del tallo (brinzales). Las aves se cuentan durante toda la visita, comparables por hora. No hay estacas de esquina ni preguntas que requieran GPS en la ficha; el punto GPS del centro es opcional.
- **Lenguaje:** el instructivo usa terminología técnica; la ficha, palabras sencillas (sin «ápice» ni «ramoneo»).
- **Altura:** se mide en cada visita, porque el costo adicional es bajo y registra pérdidas de altura por helada o ramoneo. El crecimiento se analiza en base anual.
- **Testigos y referencia:** se ubican en los predios propios. Los predios con solo encerramiento sirven para comparar siembra con restauración pasiva; los restaurados hace años, como trayectoria; los remanentes de páramo o bosque, como ecosistema de referencia.

## Rumbo del instructivo general (propuesto, en desarrollo)

- La unidad de muestreo se define con una regla general y una variante por tipo de diseño o intervención; los parámetros de cada caso van en una ficha técnica de la siembra, que llena el profesional con los documentos del contratista y verifica en campo.
- Una matriz de indicadores en tres niveles (ejecución, establecimiento, efecto ecológico) va dentro del instructivo, sin documento aparte. Cada variable de la ficha debe alimentar un indicador o servir de covariable.
- Regla de línea base tardía para siembras que no se midieron al sembrar.
- Ficha preimpresa por parcela, con especie y posición registradas en la instalación.
- El instructivo general no depende del piloto; el piloto ajusta la campaña de Barcelona y Playa Larga.

La usuaria tiene un Excel propio con 32 decisiones, su origen, respaldo y estado. No está en el repositorio.

## Pendientes

1. Polígono de las 100 ha sembradas y límites de cada sector: con eso se regenera el diseño, se calculan los estratos y se copia el diseño nuevo a la app.
2. Aprobaciones del jefe: meta de precisión, intensidad (2 % o 3 %), mínimo de 8 parcelas por estrato, línea base dentro del mes siguiente a la siembra, no reemplazar parcelas afectadas por eventos, numeración por anillos y meses del calendario.
3. Prueba piloto (4 parcelas): verificar la geometría de los núcleos, el tiempo por parcela, la ficha y la calibración entre observadores (kappa ponderado ≥ 0,61). Debe producir fotos de referencia de vigor y daño.
4. Ficha de instalación imprimible (ofrecida, no hecha).
5. El instructivo en Claude Docs (https://claude.ai/artifact/EFynMRbpg15CnC5G2DWMPs) quedó desactualizado frente a los Word; falta decidir si se borra o se deja como respaldo.
6. Instructivo general y ficha preimpresa por parcela (ver «Rumbo del instructivo general»). La ficha técnica de la siembra y la matriz de indicadores ya tienen borrador v1 en `documentos/borradores/` (generadores `ficha_tecnica_siembra.py` y `matriz_indicadores.py`); faltan su revisión y el método de cobertura y regeneración (F1 a F3), que se prueba en el piloto.
8. Dron del área SIG (Autel EVO II Pro RTK, comprado en 2023): se envía la solicitud de concepto técnico de `documentos/borradores/Solicitud_concepto_SIG_dron_v1.docx`. Es método complementario; la supervivencia sigue saliendo de las parcelas. En ladera, los vuelos bajos requieren misión de ladera (Slope) o volar más alto.
7. Pedir dentro de la empresa los documentos que entregó el contratista: diseño aprobado, informes de siembra y mantenimiento, polígonos, especies y cantidades, fechas, resiembras y obligaciones del contrato (por ejemplo, supervivencia mínima garantizada).

## Correcciones para la próxima versión

- Hecho en el instructivo de instalación: el ejemplo de corrección por pendiente usa 20° y se agregó una tabla de 10° a 30°.

- Quitar el rebrote en las plantas muertas: una planta con brotes está viva (V). Afecta la ficha («Rebrote y daños: para plantas vivas y muertas») y el instructivo de monitoreo (numeral 9.3, paso 3).
- Arreglar la referencia del SNIFA en el instructivo de monitoreo (corchetes y asteriscos sueltos).
- La leyenda de la Figura 7 (clases de daño) se corta en «patóger».
- Verificar el enlace de Aguilar-Garavito y Ramírez (2015), que apunta a un PDF de CIFOR.
- Quitar de la ficha la nota sobre medir en ladera, que no aplica a los guardabosques.
- En la versión general, quitar Barcelona y Playa Larga impresos en la ficha y los ejemplos atados al caso.
- Presentar la meta de ±8 puntos como decisión de costo frente a precisión, con el protocolo chileno como antecedente.

## Regla de trabajo con los documentos

- Los instructivos se modifican sobre el mismo archivo, sin crear versiones nuevas (pedido de la usuaria, 3 dic 2026); el historial queda en git. Los documentos nuevos en borrador van en `documentos/borradores/`.
- Toda referencia se verifica (DOI o enlace) antes de citarla, y lo que no tiene respaldo en literatura se marca como propuesta o decisión propia.

## Entorno

- El entorno de nube «app-guardabosques» permite consultar los servidores de Esri (imagen satelital y metadatos), necesarios para la máscara de vegetación.
- La usuaria escribe en español y tiene reglas de estilo de escritura en sus preferencias: sin antítesis «no es A, es B», sin fragmentos dramáticos, comas en las listas, pocos guiones largos y conclusiones que aporten algo.
- Propuesta del piloto (3 dic 2026): ahora verifica la densidad real (630, 1.360 o 1.630 plantas/ha), cuenta todos los núcleos y plantas de cada parcela de 25 × 50 m y marca solo dos núcleos por parcela; con 1.360 o más la parcela tendría 170 a 200 plantas y se decidiría reducirla. Estratificación del caso: cohorte de siembra; con lo sabido, un estrato por predio; las resiembras no crean estratos.
