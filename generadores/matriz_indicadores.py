#!/usr/bin/env python3
"""Matriz de indicadores del monitoreo de restauración (borrador v1, propuesta para el instructivo general).

Uso: python3 generadores/matriz_indicadores.py
Escribe documentos/borradores/Matriz_indicadores_v1.docx. No modifica los documentos oficiales.
"""
import os

from formato import DOCUMENTOS, construir

SALIDA = os.path.join(DOCUMENTOS, 'borradores')

# (código, nombre, definición, fórmula, unidad, fuente, frecuencia, respaldo)
EJECUCION = [
    ('E1', 'Área sembrada', 'Superficie efectivamente intervenida por la siembra.', 'Área del polígono sembrado.', 'ha', 'Polígono del ejecutor, ortomosaico de dron o digitalización propia (ficha técnica, numeral Área).', 'Una vez; se actualiza si cambia el área.', 'Dato de ejecución.'),
    ('E2', 'Plantas sembradas y densidad de siembra', 'Número de plantas establecidas por el ejecutor, incluidas las resiembras, y su densidad.', 'Plantas sembradas + resiembras; densidad = plantas sembradas ÷ área sembrada.', 'plantas; plantas/ha', 'Informes de siembra y mantenimiento (ficha técnica).', 'Una vez; se actualiza con cada resiembra.', 'Dato de ejecución.'),
    ('E3', 'Especies sembradas', 'Número de especies y proporción de cada una en lo sembrado.', 'Conteo de especies; proporción = plantas de la especie ÷ total sembrado.', 'especies; %', 'Ficha técnica, numeral Especies sembradas.', 'Una vez.', 'Dato de ejecución.'),
    ('E4', 'Inversión por hectárea', 'Costo de la siembra y su mantenimiento por unidad de área.', 'Inversión total ÷ área sembrada.', 'COP/ha', 'Contrato e informe financiero.', 'Una vez; se actualiza con cada mantenimiento pagado.', 'Dato de ejecución.'),
]
ESTABLECIMIENTO = [
    ('S1', 'Supervivencia', 'Proporción de las plantas marcadas que siguen vivas.', 'Plantas vivas (estado V) ÷ plantas marcadas en las parcelas, con la parcela como unidad (estimador de razón) e intervalo de confianza del 95 %. Se calcula por siembra o estrato.', '%', 'Ficha de campo: estado de cada planta.', 'Línea base; semestral los dos primeros años y anual después.', 'Cochran (1977); Viani et al. (2018).'),
    ('S2', 'Densidad de plantas vivas y total estimado', 'Plantas vivas por hectárea y su total en el área sembrada.', 'Densidad = vivas en las parcelas ÷ área de las parcelas; total = densidad × área sembrada (E1), con su intervalo.', 'plantas/ha; plantas', 'Ficha de campo y E1.', 'Igual que S1.', 'Cochran (1977). Es el indicador que se reporta cuando la línea base es tardía.'),
    ('S3', 'Crecimiento en altura', 'Cambio de altura de las plantas vivas.', 'Mediana del incremento anual de altura de las plantas vivas; se reporta aparte el porcentaje de plantas que perdieron altura.', 'cm/año; %', 'Ficha de campo: altura en cada visita.', 'Se mide en cada visita; se analiza por año.', 'Viani et al. (2018): la altura alcanza un error del 20 % con pocas parcelas. La mediana es una decisión propia por la asimetría esperada.'),
    ('S4', 'Estado sanitario', 'Proporción de plantas vivas con daño moderado o mayor, por tipo de daño.', 'Plantas vivas con daño de clase 2 o más (más de 25 %) ÷ plantas vivas, separado en helada, mecánico y fitosanitario.', '%', 'Ficha de campo: daños.', 'Igual que S1.', 'Clases de ICP Forests (Eichhorn et al., 2020).'),
    ('S5', 'Mortalidad por causa', 'Distribución de las plantas muertas o desaparecidas según su causa probable.', 'Plantas en cada causa ÷ plantas muertas o desaparecidas del periodo.', '%', 'Ficha de campo: estado y observaciones.', 'Igual que S1.', 'Orienta el mantenimiento; no tiene meta.'),
    ('S6', 'Costo por planta viva', 'Lo que costó cada planta que sigue viva.', 'Inversión total (E4 × E1) ÷ total estimado de plantas vivas (S2). También por hectárea establecida.', 'COP/planta; COP/ha', 'E1, E4 y S2.', 'Con cada S2.', 'Indicador propuesto para rendición de cuentas.'),
]
EFECTO = [
    ('F1', 'Cobertura leñosa', 'Proporción del suelo cubierta por copas de plantas leñosas.', 'Longitud de copa interceptada ÷ longitud del transecto, en transectos fijos dentro de cada parcela; en siembras por unidades (núcleos, parches u otras), además, el área de copa de cada unidad como elipse: π × diámetro mayor × diámetro menor ÷ 4.', '%; m² por unidad', 'Área de copa: diámetros mayor y menor de la ficha v4, que ya se miden. Transectos: variable nueva, en parcelas de seguimiento, testigo y referencia. El dron se suma cuando el área SIG confirme su viabilidad.', 'Anual.', 'Canfield (1941); Wortley et al. (2013).'),
    ('F2', 'Regeneración natural', 'Leñosas que llegaron solas, sin ser sembradas.', 'Densidad (individuos/ha) y número de especies de leñosas no sembradas en subparcelas fijas: áreas pequeñas marcadas siempre en el mismo sitio dentro de la parcela, por ejemplo cuatro de 5 × 5 m, porque contar en toda la parcela de 1.250 m² tomaría demasiado tiempo. Su número y tamaño se definen en el piloto.', 'individuos/ha; especies', 'Parcelas de seguimiento, testigo y referencia.', 'Anual.', 'Holl et al. (2020). Viani et al. (2018) muestran que la riqueza exige mucho muestreo para estabilizarse.'),
    ('F3', 'Composición de la cobertura', 'Qué tipo de vegetación ocupa el suelo y, en especial, cuánto espacio ganan las leñosas frente a las herbáceas que compiten con las plántulas y a las especies invasoras.', 'En puntos fijos del transecto (por ejemplo, cada metro) se anota qué toca el punto: leñosa sembrada; leñosa espontánea; herbácea que compite con las plántulas (pajonal, pantanera, falsa poa); especie invasora (por ejemplo, kikuyo); u otra cobertura (musgo, hojarasca o suelo descubierto). Cada categoría = puntos de la categoría ÷ puntos del transecto.', '% por categoría', 'Mismos transectos de F1; variable nueva.', 'Anual.', 'Wortley et al. (2013), para la diversidad y estructura de la vegetación. Las categorías son una propuesta propia que se ajusta en el piloto.'),
    ('F4', 'Avance frente al testigo y la referencia', 'Cuánto se diferencia la siembra del área sin siembra y cuánto se acerca al ecosistema de referencia.', 'Diferencia frente al testigo (F1, F2 o F3 de la siembra menos el del testigo) y porcentaje de la referencia (valor de la siembra ÷ valor de la referencia × 100).', 'puntos; %', 'F1 a F3 en los tres tipos de parcela.', 'Anual.', 'Gann et al. (2019); Holl y Aide (2011).'),
]


def tabla_resumen(d, filas):
    d.tabla([760, 2240, 2650, 1100, 2088], [['Código', 'Indicador', 'Fórmula', 'Unidad', 'Frecuencia']]
            + [[c, n, f, u, fr] for c, n, _, f, u, _, fr, _ in filas])


def fichas(d, filas):
    for c, n, de, f, u, fu, fr, r in filas:
        d.h3(f'{c}. {n}')
        d.tabla([2400, 6438], [
            ['Elemento', 'Contenido'],
            ['Definición', de],
            ['Fórmula', f],
            ['Unidad', u],
            ['Fuente de los datos', fu],
            ['Frecuencia', fr],
            ['Respaldo', r],
        ])


def contenido(d):
    d.titulo()

    d.nota('Importante:', 'este documento es una propuesta en borrador para el instructivo general de monitoreo. No modifica los documentos oficiales del caso Barcelona y Playa Larga, cuyo plan sigue vigente tal como está.')

    d.h1('OBJETIVO')
    d.p('Definir los indicadores con los que el área reporta el estado y el efecto de cada siembra o intervención de restauración, de modo que cualquier consulta sobre la inversión (de la Secretaría de Ambiente, de gerencia o de un ente de control) se responda con valores calculados siempre de la misma forma.')

    d.h1('ALCANCE')
    d.p('Aplica a todas las siembras que tengan ficha técnica. Los indicadores de ejecución salen de los documentos del ejecutor; los de establecimiento, de las parcelas permanentes; y los de efecto ecológico, de la comparación entre parcelas de seguimiento, testigos y referencia.')

    d.h1('CÓMO SE ORGANIZA LA MATRIZ')
    d.p('Los indicadores se agrupan en tres niveles que responden a tres preguntas distintas:', sig=True)
    d.tabla([2000, 3600, 3238], [
        ['Nivel', 'Pregunta que responde', 'De dónde salen los datos'],
        ['Ejecución', '¿Qué se hizo y cuánto costó?', 'Contrato, diseño e informes del ejecutor.'],
        ['Establecimiento', '¿Cuántas plantas sobreviven, cómo crecen y en qué estado están?', 'Parcelas permanentes con plantas marcadas.'],
        ['Efecto ecológico', '¿La siembra está cambiando el sitio frente a no sembrar y frente al ecosistema de referencia?', 'Parcelas de seguimiento, testigos y referencia.'],
    ])
    d.nota('Criterio técnico:', 'la evaluación del éxito de una restauración suele organizarse en tres grupos de atributos: estructura de la vegetación, diversidad y abundancia de especies, y procesos ecológicos (Wortley et al., 2013). Los estándares internacionales piden además comparar con un ecosistema de referencia para hablar de recuperación (Gann et al., 2019). Por eso la matriz incluye un nivel de efecto ecológico con testigos y referencia, y no se queda en la supervivencia.')
    d.p('La matriz se mantiene corta a propósito, porque cada indicador exige un número de parcelas para alcanzar una precisión dada. En ocho restauraciones jóvenes de Bosque Atlántico, la cobertura de copas y la altura alcanzaron un error de muestreo del 20 % con menos parcelas que la densidad de árboles, mientras que el número de especies no se estabilizó ni remuestreando más del 90 % de las parcelas (Viani et al., 2018). Por eso la riqueza de especies (F2) se reporta como lista acumulada y no como una cifra precisa por hectárea, y cada variable de la ficha de campo debe alimentar un indicador o servir para explicarlo; la que no cumpla ninguna de las dos funciones es candidata a salir de la ficha (ver el numeral Trazabilidad).')

    d.h1('RESUMEN DE INDICADORES')
    d.h2('Ejecución')
    tabla_resumen(d, EJECUCION)
    d.h2('Establecimiento')
    tabla_resumen(d, ESTABLECIMIENTO)
    d.h2('Efecto ecológico')
    tabla_resumen(d, EFECTO)
    d.p('Según el tipo de intervención de la ficha técnica (MADS, 2015), una siembra de restauración ecológica reporta F1 a F4; una de rehabilitación o recuperación puede limitarse a F1 y F3 si su objetivo es, por ejemplo, proteger una ronda hídrica. Un predio con solo encerramiento no tiene indicadores de establecimiento, pero sí de efecto ecológico, y sirve como testigo de restauración pasiva.')

    d.h1('TESTIGOS, REFERENCIA Y CÓMO SE REPORTAN')
    d.p('Para hablar del efecto de una siembra hacen falta dos comparaciones. La parcela **testigo** muestra qué pasa sin sembrar, por ejemplo en un predio con solo encerramiento. La parcela de **referencia** muestra hacia dónde se quiere llegar: un remanente de páramo o de bosque altoandino en buen estado (Gann et al., 2019).', sig=True)
    d.etiqueta('Cómo se eligen e instalan:')
    d.pasos([
        'Buscar en los predios propios sitios con la misma franja de altitud, pendiente y exposición parecidas y, para el testigo, el mismo uso anterior (por ejemplo, potrero). Cuanto más se parezcan, más se puede atribuir la diferencia a la siembra y no al sitio.',
        'Instalar parcelas del mismo tamaño que las de seguimiento, con los mismos transectos (F1 y F3) y las mismas subparcelas de regeneración (F2). No se marcan plantas.',
        'Instalar pocas parcelas de cada tipo por estrato (la cantidad se define con los datos del piloto) y registrar su altitud, pendiente, exposición y uso anterior en la ficha técnica.',
        'Medirlas en la misma época del año que las parcelas de seguimiento.',
    ])
    d.p('El reporte anual presenta los tres tipos de parcela lado a lado. El siguiente ejemplo usa **valores inventados**, solo para mostrar la forma:', sig=True)
    d.tabla([2300, 1300, 1300, 1300, 1300, 1338], [
        ['Indicador', 'Siembra', 'Testigo', 'Referencia', 'Frente al testigo', '% de la referencia'],
        ['F1. Cobertura leñosa (%)', '18', '6', '65', '+12 puntos', '28 %'],
        ['F2. Regeneración (individuos/ha)', '1.200', '400', '3.500', '+800', '34 %'],
        ['F3. Herbáceas que compiten (% de puntos)', '40', '70', '10', '−30 puntos', 'No aplica'],
    ])
    d.p('Con esos valores, el reporte diría: «la siembra tiene 12 puntos más de cobertura leñosa que el área solo encerrada y va en el 28 % de la cobertura del páramo de referencia; las herbáceas que compiten ocupan 30 puntos menos que en el testigo». En los indicadores donde menos es mejor, como las herbáceas que compiten o las invasoras, solo se reporta la diferencia frente al testigo y la distancia a la referencia, sin porcentaje.')

    d.h1('POR QUÉ SE MIDEN TODAS LAS PLANTAS DE CADA PARCELA')
    d.p('Una alternativa que suele proponerse es seguir una sola planta testigo por especie en cada núcleo o en cada bloque parecido de terreno. Parece más práctica, pero no permite estimar la supervivencia de la siembra: la planta se elige a mano (normalmente la que se ve mejor), una sola planta no tiene variación que medir y su muerte cambia el resultado de esa especie del 100 % al 0 %. Por eso el área mide todas las plantas marcadas dentro de parcelas ubicadas al azar, de modo que la muestra represente el total de hectáreas sembradas (Cochran, 1977).')
    d.p('Los bloques de terreno con condiciones parecidas (cohorte de siembra, predio, franja de altitud) se llaman **estratos**. El muestreo ubica parcelas al azar dentro de cada estrato y calcula los resultados por estrato y para el total. Si interesa comparar especies, se hace con todas las plantas de cada especie que caen en las parcelas, no con un individuo escogido.')
    d.p('En este documento la palabra **testigo** se reserva para las parcelas sin siembra que sirven de comparación (numeral Testigos, referencia y cómo se reportan).')

    d.h1('CÁLCULO DE LA SUPERVIVENCIA Y DE SU INTERVALO')
    d.p('Como las plantas se agrupan en parcelas, las plantas de una misma parcela no son independientes entre sí. La supervivencia de una siembra se calcula entonces como una razón entre totales por parcela y su error se estima con las parcelas como unidad (Cochran, 1977):', sig=True)
    d.pasos([
        'Para cada parcela *i*, contar las plantas vivas *yᵢ* y las plantas marcadas *xᵢ*.',
        'Supervivencia estimada: *R = Σyᵢ ÷ Σxᵢ*.',
        'Varianza aproximada: *v(R) = [1 ÷ (n · x̄²)] · Σ(yᵢ − R·xᵢ)² ÷ (n − 1)*, donde *n* es el número de parcelas y *x̄* el promedio de plantas marcadas por parcela. Con intensidades de muestreo bajas (2 a 3 %) la corrección por población finita es despreciable.',
        'Intervalo del 95 %: *R ± t · √v(R)*, con *t* de Student para *n − 1* grados de libertad.',
    ])
    d.nota('Importante:', 'calcular el intervalo como si cada planta fuera independiente (por ejemplo, con la fórmula de una proporción simple sobre todas las plantas) lo hace parecer más estrecho de lo que es. El cálculo por parcela es el que se sostiene ante una revisión técnica.')

    d.h1('FICHA DE CADA INDICADOR')
    d.h2('Ejecución')
    fichas(d, EJECUCION)
    d.h2('Establecimiento')
    fichas(d, ESTABLECIMIENTO)
    d.h2('Efecto ecológico')
    fichas(d, EFECTO)
    d.nota('Importante:', 'F1 usa en parte los diámetros de copa que la ficha v4 ya registra; los transectos de F1 y F3 y las subparcelas de regeneración de F2 son variables que la ficha v4 no tiene. Su método se define en el instructivo general y se prueba en el piloto antes de incluirlo en la ficha. Las metas de cada indicador quedan pendientes: las fija el área con los datos de la línea base.')

    d.h1('TRAZABILIDAD')
    d.p('Relación entre las variables de la ficha de campo v4 y los indicadores:', sig=True)
    d.tabla([2600, 2600, 3638], [
        ['Variable de la ficha v4', 'Indicador que alimenta', 'Decisión propuesta'],
        ['Estado (V, M, D)', 'S1, S2, S5', 'Se mantiene. Quitar el rebrote en plantas muertas: una planta con brotes está viva.'],
        ['Altura', 'S3', 'Se mantiene en cada visita.'],
        ['Daños (helada, mecánico, fitosanitario)', 'S4, S5', 'Se mantiene.'],
        ['Vigor', 'Explica S1 y S4', 'Se mantiene como variable explicativa: anticipa la mortalidad.'],
        ['Fase fenológica', 'Ninguno', 'Revisar con el área. Puede quedar como dato opcional si interesa para colecta de semillas.'],
        ['Conteo de aves', 'Ninguno', 'Revisar con el área. Si se busca medir atracción de fauna, conviene un protocolo propio fuera de la ficha.'],
        ['Posición en el núcleo', 'Explica S1 y S3', 'Se mantiene; se imprime desde la instalación.'],
        ['Diámetros mayor y menor de copa del núcleo', 'F1 (área de copa de la unidad)', 'Se mantiene.'],
        ['¿Las copas del borde se tocan?', 'Apoya F1', 'Se mantiene como dato rápido de cierre de copas.'],
    ])

    d.h1('REFERENCIAS')
    for r in [
        'Canfield, R. H. (1941). Application of the line interception method in sampling range vegetation. *Journal of Forestry, 39*(4), 388–394.',
        'Cochran, W. G. (1977). *Sampling techniques* (3.ª ed.). John Wiley & Sons.',
        'Eichhorn, J. et al. (2020). Part IV: Visual assessment of crown condition and damaging agents (versión 2020-4). En UNECE ICP Forests Programme Co-ordinating Centre (Ed.), *Manual on methods and criteria for harmonized sampling, assessment, monitoring and analysis of the effects of air pollution on forests*. Thünen Institute of Forest Ecosystems. [https://www.icp-forests.net/fileadmin/icp_forests/Dateien/Manual_Versions/2025-2026/ICPF_Manual_part04_2020-4_Crown.pdf](https://www.icp-forests.net/fileadmin/icp_forests/Dateien/Manual_Versions/2025-2026/ICPF_Manual_part04_2020-4_Crown.pdf)',
        'Gann, G. D. et al. (2019). International principles and standards for the practice of ecological restoration. Second edition. *Restoration Ecology, 27*(S1), S1–S46. [https://doi.org/10.1111/rec.13035](https://doi.org/10.1111/rec.13035)',
        'Holl, K. D. y Aide, T. M. (2011). When and where to actively restore ecosystems? *Forest Ecology and Management, 261*(10), 1558–1563. [https://doi.org/10.1016/j.foreco.2010.07.004](https://doi.org/10.1016/j.foreco.2010.07.004)',
        'Holl, K. D., Reid, J. L., Cole, R. J., Oviedo-Brenes, F., Rosales, J. A. y Zahawi, R. A. (2020). Applied nucleation facilitates tropical forest recovery: Lessons learned from a 15-year study. *Journal of Applied Ecology, 57*(12), 2316–2328. [https://doi.org/10.1111/1365-2664.13684](https://doi.org/10.1111/1365-2664.13684)',
        'Ministerio de Ambiente y Desarrollo Sostenible [MADS]. (2015). *Plan Nacional de Restauración: restauración ecológica, rehabilitación y recuperación de áreas disturbadas*. MADS. [https://www.minambiente.gov.co/wp-content/uploads/2025/12/Plan-Nacional-de-Restauracion-2-3.pdf](https://www.minambiente.gov.co/wp-content/uploads/2025/12/Plan-Nacional-de-Restauracion-2-3.pdf)',
        'Viani, R. A. G. et al. (2018). Monitoring young tropical forest restoration sites: How much to measure? *Tropical Conservation Science, 11*. [https://doi.org/10.1177/1940082918780916](https://doi.org/10.1177/1940082918780916)',
        'Wortley, L., Hero, J.-M. y Howes, M. (2013). Evaluating ecological restoration success: A review of the literature. *Restoration Ecology, 21*(5), 537–543. [https://doi.org/10.1111/rec.12028](https://doi.org/10.1111/rec.12028)',
    ]:
        d.referencia(r)


if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    construir(contenido, os.path.join(SALIDA, 'Matriz_indicadores_v1.docx'),
              titulo='MATRIZ DE INDICADORES',
              subtitulo='Monitoreo de siembras y áreas de restauración · Borrador v1',
              encabezado='Matriz de indicadores · Borrador v1 · Recurso Hídrico, Aguas de Manizales')
