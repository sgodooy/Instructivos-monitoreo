#!/usr/bin/env python3
"""Instructivo técnico de operación: monitoreo de parcelas permanentes en áreas de restauración por nucleación.

Uso: python3 generadores/instructivo_monitoreo.py
Escribe documentos/Instructivo_monitoreo_parcelas.docx. Las figuras salen de figuras/ (generadores/ilustraciones.mjs).
"""
import os

from formato import DOCUMENTOS, construir


def contenido(d):
    d.titulo()

    d.h1('OBJETIVO')
    d.p('Estandarizar los procedimientos de campo para el monitoreo de las parcelas permanentes establecidas en las áreas de restauración ecológica por nucleación aplicada de los predios gestionados por el área de Recurso Hídrico: la evaluación individual de supervivencia, altura total, vigor, fenología y daños de los individuos sembrados; la medición de la expansión de los núcleos; el registro de indicadores de regeneración natural y de fauna asociada, y el mantenimiento de la marcación permanente. Con ello se busca obtener datos homogéneos, trazables y comparables entre parcelas, sectores de siembra, predios y campañas de monitoreo, que permitan estimar con una precisión conocida la supervivencia y el desempeño de la restauración, y disponer de un documento de referencia para la capacitación, el entrenamiento y la verificación del desempeño del personal guardabosque.')

    d.h1('ALCANCE')
    d.p('Aplica a las áreas sembradas con núcleos de restauración en los predios bajo gestión del área de Recurso Hídrico de Aguas de Manizales S.A.S. E.S.P. - BIC, tanto en las siembras existentes como en las que se establezcan en otros predios. Cubre la toma de datos en campo, el diligenciamiento de la ficha de campo y el mantenimiento de la marcación permanente. La instalación de las parcelas y la marcación inicial de los individuos se rigen por el instructivo de planeación e instalación de parcelas (Aguas de Manizales, 2026), a cargo del profesional encargado del monitoreo. El diseño de la siembra, la resiembra, la digitalización de las fichas y el análisis estadístico corresponden al profesional encargado del monitoreo; el numeral 7 y el Anexo B describen el diseño de muestreo como marco de referencia del trabajo de campo.')

    d.h1('RESPONSABLES')
    d.vinetas([
        '**Guardabosque:** ejecutar la toma de datos según este instructivo; diligenciar la ficha de campo de forma completa y legible en cada visita; mantener y reponer la marcación permanente de los individuos, y reportar las novedades observadas, como mortalidad masiva, incendios, brotes de plagas o enfermedades, pérdida de marcas o daños causados por terceros.',
        '**Profesional encargado del monitoreo (área de Recurso Hídrico):** delimitar el marco de muestreo y ubicar las parcelas; instalar las parcelas y realizar la marcación inicial de los individuos según el instructivo de planeación e instalación de parcelas; programar las campañas de monitoreo; suministrar las fichas, el material de referencia y los equipos; verificar la calidad y la consistencia de las fichas; digitalizar y analizar los datos, y definir las acciones de manejo derivadas de las novedades reportadas.',
    ])

    d.h1('DEFINICIONES')
    for t, x in [
        ('Altura total', 'distancia vertical entre el nivel del suelo, en la base del tallo, y el ápice vivo más alto del individuo. En la ficha de campo se describe como la altura «hasta la punta verde más alta».'),
        ('Ápice', 'extremo de crecimiento del tallo principal o de una rama, donde se ubica la yema terminal. El ápice vivo conserva tejido verde o una yema activa.'),
        ('Brinzal', 'individuo juvenil de una especie leñosa que aún no ha desarrollado un tallo lignificado de diámetro medible. Por esa razón no se registra el diámetro del tallo en esta etapa.'),
        ('Clorosis', 'amarillamiento del follaje por pérdida de clorofila, asociado a deficiencias nutricionales, estrés hídrico, daño radicular o patógenos.'),
        ('Código del individuo', 'identificador único de cada individuo marcado, compuesto por el código del predio, el número de la parcela, el número del núcleo y el número del individuo, con la estructura [predio]-P[parcela]-N[núcleo]-I[individuo] (Aguas de Manizales, s. f.).'),
        ('Cohorte de siembra', 'conjunto de individuos sembrados en una misma campaña y en un mismo sector del predio. Las cohortes difieren en edad y en historia de manejo, por lo que cada una se trata como un estrato.'),
        ('Conglomerado', 'unidad de muestreo formada por varios elementos próximos entre sí, como la parcela y los individuos de sus núcleos. Los elementos de un conglomerado tienden a parecerse entre sí (correlación intraclase), lo que reduce la información independiente que aportan (Kish, 1965).'),
        ('Daño fitosanitario', 'daño biótico causado por insectos u otros invertebrados (defoliadores, minadores, chupadores o barrenadores) o por patógenos (hongos, bacterias o virus). Se reconoce por consumo parcial del limbo foliar con perforaciones o bordes irregulares, minas, agallas, presencia de larvas, insectos o sus excrementos, manchas foliares, necrosis localizada, marchitez o pudriciones.'),
        ('Daño mecánico', 'lesión física causada por agentes no infecciosos o por vertebrados: rotura de ramas o del tallo, descortezamiento, pisoteo, corte y ramoneo. El ramoneo se distingue del daño fitosanitario porque el brote, el ápice o la hoja se pierden completos, arrancados o cortados por un mamífero, sin señales de insectos.'),
        ('Daño por helada', 'necrosis de hojas, brotes o ápices causada por temperaturas bajo cero, frecuentes en el páramo durante las noches despejadas (heladas radiativas). Se reconoce por tejidos ennegrecidos o pardos, de aspecto quemado, más marcados en las partes expuestas del individuo.'),
        ('Defoliación', 'pérdida de follaje respecto a un individuo de referencia con follaje completo, expresada en porcentaje. Es la base de las clases de daño de este instructivo (Eichhorn et al., 2020).'),
        ('Diámetro de copa del núcleo', 'distancia horizontal entre los bordes externos de las copas del núcleo, medida a través de su centro. Se registran el diámetro mayor y el diámetro menor, perpendicular al primero.'),
        ('Estrato', 'subdivisión del área de muestreo, más homogénea internamente, en la que las parcelas se ubican y se analizan por separado.'),
        ('Fase fenológica', 'etapa del ciclo de desarrollo observada en el individuo el día de la visita: vegetativa, floración o fructificación.'),
        ('Instalación de la parcela', 'conjunto de actividades con las que se materializa la parcela en campo: ubicación sobre dos núcleos completos, orientación, numeración de los individuos, instalación de estacas y elaboración del croquis de cada núcleo. La realiza el profesional encargado una sola vez, según el instructivo de planeación e instalación de parcelas.'),
        ('Línea base', 'primera evaluación de una parcela, que establece la condición inicial contra la que se comparan las campañas siguientes.'),
        ('Malla sistemática con arranque aleatorio', 'retícula de puntos equidistantes cuya posición inicial se sortea al azar, usada para distribuir las parcelas en el área de muestreo de forma objetiva y con cobertura de todo el terreno.'),
        ('Marco de muestreo', 'polígono del área efectivamente sembrada sobre el que se distribuyen las parcelas. Excluye el bosque remanente, los drenajes, las vías y las áreas sin siembra.'),
        ('Necrosis', 'muerte de tejidos vegetales, visible como áreas pardas o negras.'),
        ('Nucleación aplicada', 'estrategia de restauración que establece grupos de plantas separados entre sí (núcleos), los cuales actúan como focos de llegada de dispersores de semillas y de regeneración natural, y se expanden con el tiempo hasta cubrir el área (Yarranton y Morrison, 1974; Reis et al., 2010; Corbin y Holl, 2012).'),
        ('Núcleo de restauración', 'grupo de 28 individuos sembrados a 2,5 m entre sí, en arreglo de tresbolillo, que ocupa un círculo de unos 14 m de diámetro, según el diseño de siembra del área (Anderson, 1953).'),
        ('Parcela permanente de monitoreo', 'unidad de muestreo fija, de 25 × 50 m (1.250 m²), que contiene dos núcleos completos y se evalúa en el mismo sitio en cada campaña.'),
        ('Percha', 'estructura o rama elevada donde se posan las aves. Las semillas que dispersan bajo ella favorecen la llegada de nuevas plantas.'),
        ('Plateo', 'remoción de la vegetación herbácea en un círculo alrededor de cada individuo (plato de siembra), para reducir la competencia por agua, luz y nutrientes.'),
        ('Posición del individuo', 'ubicación del individuo dentro del núcleo: centro (C), borde (B) o fuera del núcleo (F), esta última solo para plantas de control.'),
        ('Planta de control', 'individuo sembrado fuera del núcleo para comparar su desempeño con el de los individuos nucleados. Solo existe en algunos sitios.'),
        ('Ramoneo', 'consumo de brotes, ápices y hojas por mamíferos herbívoros. En este instructivo se registra como daño mecánico.'),
        ('Rebrote', 'emisión de brotes nuevos desde la base del tallo (rebrote basal) o desde las ramas, en general después de un daño.'),
        ('Regeneración natural', 'establecimiento espontáneo de plántulas de especies no sembradas, originadas por dispersión de semillas o por rebrote.'),
        ('Supervivencia', 'proporción de individuos vivos respecto a los establecidos originalmente, expresada en porcentaje.'),
        ('Tresbolillo', 'arreglo espacial en filas desplazadas, en el que cada individuo queda frente al espacio entre dos individuos de la fila vecina y forma triángulos equiláteros con ellos.'),
        ('Vigor', 'expresión del estado fisiológico de un individuo vivo, evaluada por la cantidad y el color del follaje y por la condición del ápice, en una escala ordinal de 1 (bueno) a 3 (malo).'),
        ('Visita extraordinaria', 'evaluación fuera del calendario, posterior a un evento que puede afectar a los individuos, como una helada fuerte, un incendio o un movimiento en masa.'),
    ]:
        d.p(f'**{t}:** {x}')

    d.h1('MATERIALES Y EQUIPOS')
    d.p('Para cada visita, el guardabosque debe contar con los siguientes elementos:', sig=True)
    d.tabla([3400, 5438], [
        ['Elemento', 'Uso'],
        ['Ficha de campo impresa, tabla de apoyo, lápiz y borrador', 'Registro de los datos de la visita, una ficha por parcela (Anexo A).'],
        ['Tarjeta de referencia de vigor y de clases de daño', 'Comparación de cada individuo con los patrones de referencia antes de calificarlo (Figuras 6 y 7).'],
        ['Regla graduada de 1 m o flexómetro, con resolución de 1 cm', 'Medición de la altura total.'],
        ['Cinta métrica de 30 m', 'Medición de los diámetros de copa de los núcleos y trazado de la parcela.'],
        ['Croquis de los núcleos de la parcela', 'Ubicación de cada individuo por su número cuando falta una estaca (numeral 10).'],
        ['Cámara fotográfica o celular con cámara; receptor GPS, si se dispone de él', 'Fotografía de cada núcleo y georreferenciación del centro de la parcela.'],
        ['Estacas, etiquetas resistentes a la humedad y a la radiación solar, y marcador permanente', 'Reposición de la marcación perdida o ilegible.'],
        ['Botas, impermeable, ropa térmica y gorra', 'Protección personal en condiciones de páramo.'],
    ])
    d.p('Las etiquetas de reposición se rotulan con el código correspondiente antes de salir, a partir de las novedades de marcación registradas en la visita anterior.')

    d.h1('SEGURIDAD EN CAMPO Y BAJO IMPACTO')
    d.p('Antes de salir, el guardabosque informa la ruta y la hora estimada de regreso. No se inicia ni se continúa el recorrido cuando se presente alguna de las siguientes condiciones:', sig=True)
    d.vinetas([
        'Tormenta eléctrica o precipitación intensa.',
        'Niebla que impida identificar la ruta de regreso o la marcación de los núcleos.',
        'Suelo saturado o pendiente inestable que no permita un apoyo firme.',
        'Humo u otras señales de incendio en el predio.',
    ])
    d.p('Si se presenta alguna de estas condiciones, se suspende la visita y se registra en la ficha qué núcleos quedaron sin evaluar y la causa. Durante una tormenta eléctrica no se permanece en las partes altas del relieve ni junto a árboles aislados. Ante señales de incendio se informa de inmediato al profesional encargado.')
    d.etiqueta('Medidas de bajo impacto:')
    d.vinetas([
        'Usar los mismos senderos de acceso en cada visita y no abrir trochas nuevas.',
        'No pisar los platos de siembra ni los individuos pequeños; aproximarse a cada individuo por el sector libre de otros individuos.',
        'No remover ni cortar vegetación, salvo la necesaria para dejar visible la estaca y su código.',
        'No dejar residuos, cintas ni estacas en desuso en el predio.',
    ])
    d.nota('Importante:', 'el pisoteo ocasionado durante la evaluación se registra como daño mecánico en la campaña siguiente y sesga los resultados. Desplazarse con cuidado dentro del núcleo forma parte del procedimiento.')

    d.h1('DISEÑO DEL MONITOREO')
    d.p('El monitoreo se realiza sobre el área efectivamente sembrada de cada predio, que constituye el marco de muestreo. El marco se delimita en el sistema de información geográfica (SIG) a partir del polígono de siembra entregado por el ejecutor o, en su defecto, del polígono digitalizado sobre imagen satelital reciente y ajustado en campo. Cuando la siembra se realiza en campañas sucesivas en distintos sectores del predio, cada sector de siembra o cohorte constituye un estrato.')
    d.p('La siembra sigue el diseño del área: núcleos de 28 individuos, a razón de unos 630 individuos por hectárea, equivalentes a 22,5 núcleos por hectárea, dispuestos en filas a lo largo de la curva de nivel (Figura 1).')
    d.figura('plano-hectarea.png', 'Distribución de los núcleos en una hectárea según el diseño de siembra: núcleos de 14 m de diámetro en tresbolillo, con 22,7 m entre centros y 19,6 m entre filas. Medidas de diseño, por verificar en campo.', 15.5)
    d.p('La unidad de muestreo es una parcela permanente rectangular de 25 × 50 m (1.250 m²), anclada a dos núcleos contiguos de una misma fila, de modo que ambos quedan completos dentro de ella (Figura 2). El lado mayor se orienta a lo largo de la curva de nivel. Cada parcela contiene 56 individuos.')
    d.figura('plano-parcela.png', 'Parcela permanente de 25 × 50 m anclada a dos núcleos contiguos de una misma fila. Medidas de diseño, por verificar en campo.', 15.5)
    d.nota('Importante:', 'las medidas de las Figuras 1 y 2 corresponden al diseño de siembra: 630 individuos por hectárea, 28 individuos por núcleo, 2,5 m entre individuos y núcleos de unos 14 m de diámetro. Se verifican en la prueba piloto y en la línea base. Si la siembra ejecutada difiere del diseño, la parcela se ajusta para contener dos núcleos completos y el ajuste se registra en la ficha.')
    d.nota('Criterio técnico:', 'las parcelas permanentes permiten seguir a los mismos individuos en el tiempo y separar el cambio real de la variación entre sitios (Aguilar-Garavito y Ramírez, 2015). Evaluar núcleos completos respeta la unidad de siembra, que es también la unidad de evaluación de la nucleación aplicada (Holl et al., 2020). Dado que los individuos de un mismo núcleo están correlacionados, la parcela se trata como un conglomerado y es la unidad de análisis (Kish, 1965).')
    d.p('Las parcelas se distribuyen en cada estrato mediante una malla sistemática con arranque aleatorio (Figura 3). El número mínimo de parcelas corresponde a una intensidad de muestreo del 2 % del área sembrada (Aguas de Manizales, s. f.) y se calcula como n = 0,02 × A ÷ 0,125, donde A es el área sembrada en hectáreas y 0,125 ha es el área de una parcela; el resultado se redondea al entero superior. El número definitivo se ajusta a la precisión requerida, como se explica en el Anexo B.', sig=True)
    d.tabla([2200, 2200, 2219, 2219], [
        ['Área sembrada', 'Parcelas al 2 %', 'Parcelas al 3 %', 'Individuos al 3 %'],
        ['25 ha', '4', '6', '336'],
        ['50 ha', '8', '12', '672'],
        ['100 ha', '16', '24', '1.344'],
        ['200 ha', '32', '48', '2.688'],
    ])
    d.figura('malla-muestreo.png', 'Esquema de la malla sistemática con arranque aleatorio sobre el marco de muestreo de un predio con tres sectores de siembra. Los nodos que caen en bosque remanente, drenajes, vías o áreas sin siembra se eliminan sin reemplazo.', 15.5)
    d.p('Los nodos de la malla que caen fuera del marco de muestreo, como bosque remanente, drenajes o vías, se eliminan sin reemplazo, porque no pertenecen a la población objetivo. Como apoyo para identificarlos se puede usar una máscara de vegetación densa calculada sobre imagen satelital, a partir de los píxeles de baja reflectancia y dominancia del verde; cada caso se confirma sobre la imagen o en campo. La orientación preliminar de cada parcela se obtiene en el escritorio con un modelo digital de elevación, alineando el lado mayor con la curva de nivel.')
    d.nota('Importante:', 'la ubicación obtenida en el escritorio es preliminar. La ubicación definitiva de cada parcela es la que se materializa en campo, sobre dos núcleos reales, y se registra en la línea base.')
    d.p('**Frecuencia:** línea base al instalar la parcela; luego, una campaña semestral durante los dos primeros años y una anual a partir del tercero. Después de una helada fuerte, un incendio o un movimiento en masa se realiza una visita extraordinaria a las parcelas afectadas.')
    d.p('**Calendario por estratos:** para distribuir la carga de trabajo, las campañas se programan de forma escalonada por sectores de siembra, de modo que cada cierto intervalo, por ejemplo cada dos meses, se evalúa un estrato distinto. Cada estrato se evalúa siempre en los mismos meses del año. La tabla presenta un ejemplo; los meses los define el área:', sig=True)
    d.tabla([3400, 5438], [
        ['Estrato', 'Meses de evaluación (ejemplo)'],
        ['Sector de siembra 1', 'Enero y julio'],
        ['Sector de siembra 2', 'Marzo y septiembre'],
        ['Sector de siembra 3', 'Mayo y noviembre, desde su línea base'],
    ])
    d.nota('Criterio técnico:', 'en el páramo, la precipitación, la nubosidad y la frecuencia de heladas varían a lo largo del año, y con ellas la condición de los individuos. Si un estrato se evalúa en épocas distintas, el efecto estacional se confunde con el efecto de la restauración (confusión de efectos). Evaluar cada estrato en los mismos meses hace comparables sus campañas; en las comparaciones entre estratos se considera la época de evaluación de cada uno.')

    d.h1('FICHA DE CAMPO Y CODIFICACIÓN')
    d.p('Los datos de cada visita se registran en la ficha de campo, una por parcela y por campaña (Anexo A). La ficha contiene una hoja de identificación de la parcela, una hoja por núcleo y una hoja de regeneración natural, estado de la parcela y cierre. Una vez diligenciada, se entrega al profesional encargado para su revisión y digitalización. Cada individuo se identifica con un código de cuatro componentes:', sig=True)
    d.tabla([3400, 5438], [
        ['Componente del código', 'Significado'],
        ['Código del predio', 'Abreviatura de dos letras asignada por el área a cada predio, por ejemplo AB.'],
        ['P03', 'Número de la parcela, único dentro del predio.'],
        ['N01 o N02', 'Núcleo 1 o núcleo 2 de la parcela.'],
        ['I07', 'Número del individuo en el núcleo, de 1 a 28, igual al de su estaca.'],
        ['AB-P03-N01-I07', 'Código completo del individuo, registrado en su estaca.'],
    ])
    d.etiqueta('Convenciones de la ficha:')
    d.vinetas([
        'Posición: C, centro del núcleo; B, borde; F, fuera del núcleo (planta de control).',
        'Estado: V, vivo; M, muerto; D, desaparecido.',
        'Rebrote: S, presente; N, ausente.',
        'Fase fenológica: Ve, vegetativa; Fl, floración; Fr, fructificación; NO, no observable.',
    ])
    d.etiqueta('Reglas de registro:')
    d.vinetas([
        'Altura total en centímetros, sin decimales: 35, y no 0,35.',
        'Diámetros de copa del núcleo en metros, con un decimal: 12,5.',
        'Vigor y clases de daño con un único valor entero, sin rangos: 2, y no 1-2.',
        'La casilla que no aplica se deja en blanco; la medición que no pudo realizarse se marca con un guion (-) y su causa se anota en la observación.',
    ])
    d.nota('Importante:', 'cada dato de la ficha corresponde a lo observado en la visita. Está prohibido transcribir datos de campañas anteriores o completar casillas por estimación. Si un individuo no pudo evaluarse, su fila lleva un guion y la causa en la observación.')

    d.h1('PROCEDIMIENTOS DE MONITOREO')
    d.p('En cada visita se recomienda seguir este orden:', sig=True)
    d.pasos([
        'Registrar los datos generales de la parcela (numeral 9.1).',
        'Evaluar individuo por individuo el núcleo 1 (numerales 9.2 a 9.5).',
        'Medir los diámetros de copa del núcleo 1 y fotografiarlo (numeral 9.6).',
        'Repetir los pasos 2 y 3 en el núcleo 2.',
        'Registrar la regeneración natural, la fauna asociada y el estado de la parcela (numerales 9.7 y 9.8).',
        'Cerrar la visita (numeral 9.9).',
    ])

    d.h2('Datos generales de la parcela')
    d.p('**Objetivo:** identificar la visita y registrar las condiciones del día y del periodo previo que pueden explicar cambios en los individuos.')
    d.p('**Frecuencia:** en cada visita.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Ubicar la parcela por la marcación de sus núcleos y el código de las estacas. Si se dispone de receptor GPS, registrar la posición del centro de la parcela con su precisión.',
        'Registrar en la ficha el predio, el número de la parcela, el semestre y el año, el tipo de visita, la fecha, la hora de inicio y los observadores.',
        'Registrar la condición meteorológica del momento y la ocurrencia de heladas desde la visita anterior, con su fecha aproximada.',
        'Verificar la marcación de los individuos y registrar cuántas estacas se repusieron y cuántas faltan (numeral 10).',
    ])

    d.h2('Orden de evaluación, posición y especie')
    d.p('**Objetivo:** evaluar todos los individuos del núcleo una sola vez y siempre en el mismo orden, para garantizar la correspondencia de cada registro entre campañas.')
    d.p('**Frecuencia:** en cada visita, en los dos núcleos de la parcela.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Ubicar la estaca del individuo número 1 del núcleo.',
        'Evaluar los individuos en el orden de su número de estaca, del 1 al 28 (Figura 4).',
        'Registrar cada individuo en la fila de su número, incluidos los muertos y los desaparecidos.',
        'Registrar la posición del individuo: C, B o F.',
        'Registrar la especie con su nombre común y su nombre científico. Si la identificación no es segura, anotar «Por confirmar» y describir los caracteres diagnósticos en la observación, para su verificación posterior.',
    ])
    d.figura('numeracion-nucleo.png', 'Numeración de los 28 individuos de un núcleo por anillos, en sentido horario desde el individuo más cercano al norte, y punto de toma de la fotografía del núcleo.', 15.5)
    d.nota('Criterio técnico:', 'un orden de evaluación fijo evita omisiones y dobles registros. El protocolo del área establece la numeración desde el individuo más cercano al norte y en sentido horario (Aguas de Manizales, s. f.); la numeración por anillos de la Figura 4 es la forma propuesta por el equipo para aplicar esa regla en núcleos de varias filas y se valida en la prueba piloto. La numeración se asigna una sola vez, durante la instalación de la parcela, conforme al instructivo de planeación e instalación de parcelas, y desde entonces rige el número de la estaca.')

    d.h2('Estado, rebrote y altura total')
    d.p('**Objetivo:** determinar la supervivencia y el crecimiento en altura de los individuos.')
    d.p('**Frecuencia:** en cada visita, individuo por individuo.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Examinar el individuo completo y registrar su estado: V si conserva tejido foliar verde; M si permanece en su sitio sin tejido foliar verde ni yemas activas; D si fue sembrado y ya no está presente.',
        'En los individuos desaparecidos, dejar en blanco el resto de la fila y describir en la observación la condición del sitio, por ejemplo hoyo vacío, plato cubierto por vegetación o estaca sin individuo.',
        'En los individuos vivos y muertos, registrar la presencia de rebrote basal o en ramas: S o N.',
        'En los individuos vivos, medir la altura total en centímetros, en vertical, desde el nivel del suelo en la base del tallo hasta el ápice vivo más alto (Figura 5).',
    ])
    d.figura('medir-altura.png', 'Medición de la altura total: distancia vertical desde el nivel del suelo, en la base del tallo, hasta el ápice vivo más alto.', 15.5)
    d.etiqueta('Recomendaciones adicionales para el estado y la altura:')
    d.vinetas([
        'Un individuo con la parte aérea seca puede rebrotar desde la base. Antes de registrarlo como muerto, revisar la presencia de tejido verde o de yemas activas cerca del cuello de la raíz.',
        'Si el individuo está doblado o inclinado, se mide en vertical en su posición actual y se anota la condición en la observación.',
    ])

    d.h2('Vigor y fase fenológica')
    d.p('**Objetivo:** registrar el estado fisiológico y la fase de desarrollo de cada individuo vivo.')
    d.p('**Frecuencia:** en cada visita, solo en los individuos vivos.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Comparar el individuo con los patrones de la Figura 6 y de la tarjeta de referencia, y registrar el vigor: 1, bueno; 2, regular; 3, malo.',
        'Si el individuo presenta características de dos clases, registrar la de peor condición.',
        'Registrar la fase fenológica: Ve si solo presenta estructuras vegetativas; Fl si presenta botones florales o flores; Fr si presenta frutos inmaduros o maduros; NO si no es posible observarla.',
    ])
    d.figura('vigor.png', 'Clases de vigor de un individuo vivo.', 15.5)
    d.tabla([1100, 1700, 6038], [
        ['Vigor', 'Clase', 'Descripción'],
        ['1', 'Bueno', 'Follaje abundante y verde; ápice vivo con brotación nueva.'],
        ['2', 'Regular', 'Clorosis parcial o follaje escaso, o ápice vivo sin brotación nueva.'],
        ['3', 'Malo', 'Clorosis o necrosis generalizada, o ápice muerto; individuo en declive.'],
    ])
    d.nota('Criterio técnico:', 'la escala ordinal de vigor se basa en los criterios de evaluación de la condición de copa de ICP Forests, que consideran la pérdida y la decoloración del follaje y el estado del brote (Eichhorn et al., 2020). Su aplicación consistente exige patrones de referencia comunes y una calibración entre observadores en la primera campaña.')

    d.h2('Daños')
    d.p('**Objetivo:** cuantificar la severidad del daño mecánico, del daño fitosanitario y del daño por helada en cada individuo.')
    d.p('**Frecuencia:** en cada visita, en los individuos vivos y muertos.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Examinar el follaje completo del individuo, hojas y ápices, e identificar el agente de cada daño con los criterios de la tabla y de las definiciones (numeral 4).',
        'Estimar la proporción del follaje afectada por cada tipo de daño y registrar su clase, de 0 a 4 (Figura 7).',
        'Calificar el daño por helada solo si hubo heladas desde la visita anterior; en caso contrario, la casilla se deja en blanco.',
        'En los individuos muertos, registrar la clase 4 en el daño que causó la muerte, si es identificable, y describirlo en la observación.',
    ])
    d.tabla([800, 1500, 2179, 2180, 2179], [
        ['Clase', 'Follaje afectado', 'Helada', 'Mecánico', 'Fitosanitario'],
        ['0', 'Hasta 10 %', 'Sin necrosis visible o muy leve', 'Sin lesiones o lesiones superficiales', 'Sin síntomas ni signos, o muy escasos'],
        ['1', '11 a 25 %', 'Necrosis de ápices u hojas aisladas', 'Rotura de ramas pequeñas o ramoneo de algunos brotes', 'Defoliación por insectos o manchas foliares localizadas'],
        ['2', '26 a 60 %', 'Necrosis de buena parte del follaje', 'Rotura de ramas principales, pisoteo o herida parcial del tallo', 'Ataque extendido en el follaje'],
        ['3', 'Más de 60 % (vivo)', 'Necrosis casi total; rebrote basal', 'Tallo partido o herida anular', 'Afectación casi total; ataque activo'],
        ['4', 'Muerto por el agente', 'Muerto por helada', 'Destruido o arrancado', 'Muerto por plaga o enfermedad'],
    ])
    d.figura('clases-dano.png', 'Clases de daño según la proporción del follaje afectado. Las mismas clases se aplican a los tres tipos de daño.', 15.5)
    d.nota('Criterio técnico:', 'las clases de 0 a 4 adoptan los límites de las clases de defoliación de ICP Forests: hasta 10 %, de 11 a 25 %, de 26 a 60 % y más de 60 % (Eichhorn et al., 2020). La clasificación por intervalos es más rápida y más repetible entre observadores que la estimación de un porcentaje exacto. La pérdida de follaje por consumo se asigna según el agente: a daño fitosanitario cuando la causan invertebrados (perforaciones, bordes irregulares, minas o presencia de insectos) y a daño mecánico cuando la causan vertebrados (ramoneo de brotes o ápices completos).')

    d.h2('Crecimiento del núcleo y registro fotográfico')
    d.p('**Objetivo:** medir la expansión de la cobertura de cada núcleo y obtener una serie fotográfica comparable entre campañas.')
    d.p('**Frecuencia:** en cada visita, al terminar la evaluación de los individuos de cada núcleo.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Medir con la cinta el diámetro mayor de copa del núcleo, entre los bordes externos de las copas y a través del centro del núcleo (Figura 8).',
        'Medir el diámetro menor, perpendicular al mayor.',
        'Registrar ambos diámetros en metros, con un decimal.',
        'Registrar el grado de contacto entre las copas de los individuos del borde: sí, en parte o no.',
        'Tomar una fotografía desde el individuo número 1 hacia el centro del núcleo, con la cámara en posición horizontal y a la altura del pecho.',
        'Registrar en la ficha si se tomó la fotografía y el nombre del archivo: Parcela_[número]_Nucleo_[1 o 2]_[año-mes-día].jpg.',
    ])
    d.figura('diametros-nucleo.png', 'Diámetros de copa mayor y menor del núcleo, medidos entre los bordes externos de las copas.', 15.5)
    d.etiqueta('Recomendaciones adicionales para el registro fotográfico:')
    d.vinetas([
        'La fotografía tomada siempre desde el mismo punto, con la misma dirección y a la misma altura, conforma una serie que documenta el desarrollo del núcleo entre campañas.',
    ])

    d.h2('Regeneración natural y fauna asociada')
    d.p('**Objetivo:** registrar indicadores del efecto de nucleación, que es la llegada de propágulos, dispersores y nuevas plantas al entorno de los núcleos (Reis et al., 2010; Corbin y Holl, 2012).')
    d.p('**Frecuencia:** en cada visita, durante el recorrido de la parcela.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Recorrer la parcela y registrar la abundancia de regeneración natural en clases: ninguna, de 1 a 5, de 6 a 20 o más de 20 plántulas. Si se reconoce alguna especie, anotarla.',
        'Registrar la cantidad aproximada de aves observadas o escuchadas durante toda la visita a la parcela y su identificación, si se conoce. Como la ficha registra la hora de inicio y de fin, el conteo puede expresarse por hora de observación; la duración típica de la visita se establece en la prueba piloto.',
        'Registrar los rastros de fauna observados: huellas, excrementos, madrigueras o comederos.',
        'Registrar la presencia de perchas en el entorno de los núcleos y si bajo ellas hay semillas o excrementos.',
        'Registrar la presencia de individuos con frutos en el entorno de la parcela y su especie.',
    ])

    d.h2('Estado de la parcela y mantenimiento')
    d.p('**Objetivo:** registrar la competencia de la vegetación herbácea y las labores de mantenimiento, como variables explicativas del desempeño de los individuos.')
    d.p('**Frecuencia:** en cada visita.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Evaluar la cobertura de la vegetación herbácea sobre los platos de siembra: limpio, media o cubierto.',
        'Registrar las labores de mantenimiento realizadas en la visita: plateo, resiembra, tutorado, reposición de marcación o ninguna.',
    ])
    d.nota('Importante:', 'dentro de las parcelas no se resiembran los individuos muertos, para no alterar la estimación de la supervivencia. Si el área decide resembrar, el individuo nuevo recibe un código nuevo, se registra en la observación y nunca hereda el número del individuo reemplazado.')

    d.h2('Cierre de la visita')
    d.p('**Objetivo:** dejar la ficha completa, verificada y disponible para su digitalización.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Registrar en el campo de observaciones generales los cambios relevantes respecto a la campaña anterior.',
        'Verificar que estén diligenciadas las filas de los dos núcleos y las casillas de la parcela.',
        'Registrar la hora de fin y firmar la ficha.',
        'Entregar la ficha y las fotografías al profesional encargado del monitoreo, a más tardar al día siguiente de la visita.',
    ])

    d.h1('MANTENIMIENTO DE LA MARCACIÓN')
    d.p('**Objetivo:** conservar la identificación individual que permite el seguimiento de cada individuo en el tiempo.')
    d.p('**Frecuencia:** en cada visita.')
    d.p('La marcación inicial de los individuos (orientación, numeración, instalación de estacas y croquis de cada núcleo) se realiza durante la instalación de la parcela, conforme al instructivo de planeación e instalación de parcelas; la regla de numeración se ilustra en la Figura 4. En cada visita, el guardabosque mantiene esa marcación de la siguiente manera:', sig=True)
    d.pasos([
        'Verificar que cada individuo conserve su estaca y que el código sea legible.',
        'Si falta una estaca, identificar el individuo por su posición en el croquis del núcleo y reponer la estaca en el mismo sitio, con el mismo código, usando una etiqueta preparada antes de la visita.',
        'Si el individuo no puede identificarse con certeza en el croquis, no reponer la estaca: registrar la situación en la observación e informar al profesional encargado.',
        'Registrar en la ficha el número de estacas repuestas y faltantes.',
    ])
    d.nota('Importante:', 'un individuo muerto o desaparecido conserva su estaca y su código, y su número no se asigna a otro individuo. Si la etiqueta se sujeta al individuo, se deja holgada para evitar el estrangulamiento del tallo durante el crecimiento; en individuos de porte muy pequeño, la etiqueta se instala solo en la estaca.')

    d.h1('REFERENCIAS')
    for r in [
        'Aguas de Manizales S.A.S. E.S.P. BIC, Área de Recurso Hídrico. (s. f.). *Protocolo de monitoreo forestal: parcelas permanentes de seguimiento en zona de páramo* [Documento técnico de uso interno].',
        'Aguas de Manizales S.A.S. E.S.P. BIC, Área de Recurso Hídrico. (2026). *Instructivo técnico de operación: planeación e instalación de parcelas permanentes de monitoreo en áreas de restauración por nucleación* [Documento técnico de uso interno].',
        'Aguilar-Garavito, M. y Ramírez, W. (Eds.). (2015). *Monitoreo a procesos de restauración ecológica aplicado a ecosistemas terrestres*. Instituto de Investigación de Recursos Biológicos Alexander von Humboldt. [https://cifor-icraf.org/publications/pdf_files/Books/BGuariguata150101.pdf](https://cifor-icraf.org/publications/pdf_files/Books/BGuariguata150101.pdf)',
        'Anderson, M. L. (1953). Spaced-group planting. *Unasylva, 7*(2). FAO. [https://www.fao.org/4/x5367e/x5367e02.htm](https://www.fao.org/4/x5367e/x5367e02.htm)',
        'Brack, C. L. y Wood, G. B. (1998). *Forest mensuration: Measuring trees, stands and forests for effective forest management*. Australian National University. [https://fennerschool-associated.anu.edu.au/mensuration/BrackandWood1998/SAMPLE1.HTM](https://fennerschool-associated.anu.edu.au/mensuration/BrackandWood1998/SAMPLE1.HTM)',
        'Clemson Cooperative Extension. (s. f.). *How to conduct a timber cruise*. Clemson University. [https://lgpress.clemson.edu/publication/how-to-conduct-a-timber-cruise/](https://lgpress.clemson.edu/publication/how-to-conduct-a-timber-cruise/)',
        'Cochran, W. G. (1977). *Sampling techniques* (3.ª ed.). John Wiley & Sons.',
        'Corbin, J. D. y Holl, K. D. (2012). Applied nucleation as a forest restoration strategy. *Forest Ecology and Management, 265*, 37–46. [https://doi.org/10.1016/j.foreco.2011.10.013](https://doi.org/10.1016/j.foreco.2011.10.013)',
        'Eichhorn, J. et al. (2020). Part IV: Visual assessment of crown condition and damaging agents (versión 2020-4). En UNECE ICP Forests Programme Co-ordinating Centre (Ed.), *Manual on methods and criteria for harmonized sampling, assessment, monitoring and analysis of the effects of air pollution on forests*. Thünen Institute of Forest Ecosystems. [https://www.icp-forests.net/fileadmin/icp_forests/Dateien/Manual_Versions/2025-2026/ICPF_Manual_part04_2020-4_Crown.pdf](https://www.icp-forests.net/fileadmin/icp_forests/Dateien/Manual_Versions/2025-2026/ICPF_Manual_part04_2020-4_Crown.pdf)',
        'FAO. (s. f.). *Sustainable forest management toolbox: Forest inventory*. Organización de las Naciones Unidas para la Alimentación y la Agricultura. [https://www.fao.org/sustainable-forest-management-toolbox/modules/forest-inventory/](https://www.fao.org/sustainable-forest-management-toolbox/modules/forest-inventory/)',
        'Holl, K. D., Reid, J. L., Cole, R. J., Oviedo-Brenes, F., Rosales, J. A. y Zahawi, R. A. (2020). Applied nucleation facilitates tropical forest recovery: Lessons learned from a 15-year study. *Journal of Applied Ecology, 57*(12), 2316–2328. [https://doi.org/10.1111/1365-2664.13684](https://doi.org/10.1111/1365-2664.13684)',
        'Kish, L. (1965). *Survey sampling*. John Wiley & Sons.',
        "Körner, C. (2007). The use of 'altitude' in ecological research. *Trends in Ecology & Evolution, 22*(11), 569–574. [https://doi.org/10.1016/j.tree.2007.09.006](https://doi.org/10.1016/j.tree.2007.09.006)",
        'Reis, A., Bechara, F. C. y Tres, D. R. (2010). Nucleation in tropical ecological restoration. *Scientia Agricola, 67*(2), 244–250. [https://doi.org/10.1590/S0103-90162010000200018](https://doi.org/10.1590/S0103-90162010000200018)',
        'Sistema Nacional de Información de Fiscalización Ambiental [SNIFA]. (s. f.). *Protocolo de inventario de prendimiento de plantaciones* [Documento técnico]. Superintendencia del Medio Ambiente de Chile. [https://snifa.sma.gob.cl/General/Descargar/20612018671](https://snifa.sma.gob.cl/General/Descargar/20612018671)',
        'Viani, R. A. G. et al. (2018). Monitoring young tropical forest restoration sites: How much to measure? *Tropical Conservation Science, 11*. [https://doi.org/10.1177/1940082918780916](https://doi.org/10.1177/1940082918780916)',
        'Yarranton, G. A. y Morrison, R. G. (1974). Spatial dynamics of a primary succession: Nucleation. *Journal of Ecology, 62*(2), 417–428. [https://doi.org/10.2307/2258988](https://doi.org/10.2307/2258988)',
    ]:
        d.referencia(r)

    d.espacio()
    d.anexo('ANEXO A.  FICHA DE CAMPO')
    d.p('La ficha de campo es el registro oficial de cada visita. Se diligencia una por parcela y por campaña, con las siguientes reglas:', sig=True)
    d.vinetas([
        'Cada individuo se registra en la fila de su número de estaca, aunque esté muerto o desaparecido.',
        'El guion (-) indica una medición que no pudo realizarse; la casilla en blanco, una que no aplica.',
        'Se aplican las convenciones y reglas de registro del numeral 8.',
        'La ficha se entrega al profesional encargado para su revisión y digitalización.',
    ])
    d.anexo_sub('Hoja 1. Identificación de la parcela, instrucciones, clases de daño y vigor.')
    d.tabla([3400, 5438], [
        ['Campo', 'Contenido'],
        ['ID', 'Identificador de la visita, asignado al digitalizar la ficha.'],
        ['Semestre y año', 'Periodo de la campaña.'],
        ['Predio y parcela', 'Predio y número de la parcela.'],
        ['Tipo de visita', 'Línea base, semestral o extraordinaria.'],
        ['Fecha y horas', 'Fecha de la visita, hora de inicio y hora de fin.'],
        ['Observadores', 'Nombres del personal que realiza la visita.'],
        ['Punto GPS del centro', 'Coordenadas y precisión, si se dispone de receptor GPS; si no, en blanco.'],
        ['Área de la parcela', '1.250 m² (25 × 50 m), salvo ajuste registrado en la instalación.'],
        ['Clima y helada', 'Condición meteorológica del momento y heladas desde la visita anterior, con su fecha aproximada (numeral 9.1).'],
        ['Estacas', 'Estado de la marcación: completa, estacas repuestas y estacas faltantes (numeral 10).'],
    ])
    d.anexo_sub('Hojas 2 y 3. Núcleo 1 y núcleo 2.')
    d.tabla([3400, 5438], [
        ['Campo', 'Contenido'],
        ['Código de los individuos', 'Código del predio y número de la parcela, que completan el código de cada individuo.'],
        ['Único núcleo completo', 'Se marca si la parcela solo contiene un núcleo completo.'],
        ['N.°', 'Número del individuo según su estaca, de 1 a 28 (numeral 9.2).'],
        ['Pos.', 'Posición: C, B o F (numeral 9.2).'],
        ['Especie', 'Nombre común y nombre científico, o «Por confirmar».'],
        ['Estado y rebrote', 'V, M o D; S o N (numeral 9.3).'],
        ['Altura', 'Altura total en centímetros, solo en individuos vivos (numeral 9.3).'],
        ['Vigor y fase', 'Vigor de 1 a 3 y fase fenológica Ve, Fl, Fr o NO, solo en individuos vivos (numeral 9.4).'],
        ['Daño', 'Clase de 0 a 4 de daño mecánico, fitosanitario y por helada (numeral 9.5).'],
        ['Observación', 'Información que explique el registro del individuo: inclinación, ramoneo, estaca repuesta o especie por confirmar.'],
        ['Crecimiento del núcleo', 'Diámetros de copa mayor y menor, contacto entre copas, fotografía y nombre del archivo (numeral 9.6).'],
    ])
    d.anexo_sub('Hoja 4. Regeneración natural, estado de la parcela y cierre.')
    d.tabla([3400, 5438], [
        ['Campo', 'Contenido'],
        ['Plántulas no sembradas', 'Clase de abundancia de la regeneración natural y especies reconocidas (numeral 9.7).'],
        ['Aves, rastros, perchas y frutos', 'Registros de fauna asociada y de oferta de frutos durante la visita (numeral 9.7).'],
        ['Vegetación herbácea y mantenimiento', 'Cobertura sobre los platos de siembra y labores realizadas (numeral 9.8).'],
        ['Observaciones generales', 'Cambios relevantes respecto a la campaña anterior (numeral 9.9).'],
        ['Resumen', 'Individuos sembrados, vivos, muertos y desaparecidos, y supervivencia por núcleo y por parcela, calculados al digitalizar: supervivencia = vivos ÷ sembrados × 100.'],
        ['Firmas', 'Observador, revisor y fecha.'],
    ])

    d.espacio()
    d.anexo('ANEXO B.  SUSTENTO DEL TAMAÑO DE MUESTRA')
    d.p('Este anexo presenta el criterio estadístico para definir el número de parcelas de un área sembrada, la precisión que ofrece la intensidad mínima del 2 % y el procedimiento para confirmar el tamaño de muestra con los datos de la línea base. Está dirigido al profesional encargado del monitoreo. Los ejemplos numéricos se calculan para un área sembrada de 100 ha.')
    d.anexo_sub('Tamaño de muestra en función de la precisión.')
    d.p('La representatividad de una muestra depende del número de unidades evaluadas y de su variabilidad, más que de la fracción del área que cubren. Por ello, el tamaño de muestra se determina a partir de la precisión requerida: n = (t × s ÷ E)², donde s es la desviación estándar entre parcelas, E es el error admisible y t es el valor de la distribución t de Student al 95 % de confianza (Cochran, 1977). Viani et al. (2018) aplicaron este enfoque al monitoreo de restauraciones tempranas y encontraron que el número de parcelas necesario varía según el indicador evaluado. La intensidad del 2 % del protocolo del área (Aguas de Manizales, s. f.) se adopta como mínimo y se contrasta con la precisión que ofrece.')
    d.p('En los inventarios forestales es usual expresar el esfuerzo de muestreo como porcentaje del área, con intensidades que suelen ir del 2 al 10 % o más; en inventarios de madera, por ejemplo, se emplean intensidades del 5, 10 o 20 % (Clemson Cooperative Extension, s. f.). Ese rango es una convención operativa útil para la planificación; el tamaño de muestra lo determinan la variabilidad y la precisión requerida, y la fracción muestreada solo interviene en el cálculo cuando supera cerca del 5 % de la población, a través de la corrección por población finita (Cochran, 1977).')
    d.nota('Criterio técnico:', 'los individuos de un mismo núcleo comparten micrositio, sustrato, exposición y manejo, por lo que sus respuestas están correlacionadas. En consecuencia, no constituyen observaciones independientes: con 16 parcelas se evalúan 896 individuos, pero la unidad de muestreo es la parcela (Kish, 1965). Los cálculos de este anexo se basan en el número de parcelas.')
    d.anexo_sub('Precisión según el número de parcelas.')
    d.p('La variabilidad de la supervivencia entre parcelas se estima con la línea base. La sola variación binomial, con 56 individuos por parcela y una supervivencia cercana al 80 %, genera una desviación de unos 5 puntos porcentuales entre parcelas; la heterogeneidad del terreno de montaña la incrementa. Por ello se consideran escenarios de 10 a 25 puntos. La tabla presenta el error de estimación de la supervivencia al 95 % de confianza para un área sembrada de 100 ha:', sig=True)
    d.tabla([2238, 2200, 2200, 2200], [
        ['Desviación entre parcelas (s)', '16 parcelas (2 %)', '24 parcelas (3 %)', '32 parcelas (4 %)'],
        ['10 puntos', '±5,3 puntos', '±4,2 puntos', '±3,6 puntos'],
        ['15 puntos', '±8,0 puntos', '±6,3 puntos', '±5,4 puntos'],
        ['20 puntos', '±10,7 puntos', '±8,4 puntos', '±7,2 puntos'],
        ['25 puntos', '±13,3 puntos', '±10,6 puntos', '±9,0 puntos'],
    ])
    d.p('Número de parcelas requerido para dos niveles de precisión:', sig=True)
    d.tabla([2838, 3000, 3000], [
        ['Desviación entre parcelas (s)', 'Error de ±10 puntos', 'Error de ±8 puntos'],
        ['10 puntos', '7 parcelas', '9 parcelas'],
        ['15 puntos', '12 parcelas', '16 parcelas'],
        ['20 puntos', '18 parcelas', '27 parcelas'],
        ['25 puntos', '27 parcelas', '40 parcelas'],
    ])
    d.p('Para la altura media, la variabilidad entre parcelas se expresa como coeficiente de variación (CV). Con un CV de 30, 40 o 50 %, 16 parcelas estiman la altura media con un error de ±16,0, ±21,3 o ±26,6 %, y 24 parcelas, con ±12,7, ±16,9 o ±21,1 %.')
    d.p('Se propone como meta estimar la supervivencia con un error de ±8 puntos porcentuales, equivalente al 10 % relativo de una supervivencia del 80 %, y la altura media con un error de ±20 %, ambas al 95 % de confianza. La meta de supervivencia corresponde al error máximo de 10 % al 95 % de confianza establecido para el prendimiento de plantaciones en un protocolo de inventario publicado en el Sistema Nacional de Información de Fiscalización Ambiental de Chile (SNIFA, s. f.). La meta de altura corresponde al error de muestreo de 20 % empleado por Viani et al. (2018) para dimensionar el monitoreo de restauraciones tempranas.')
    d.p('Con la intensidad del 2 %, la meta de supervivencia solo se cumple si la desviación entre parcelas no supera 15 puntos, condición poco probable en terrenos de montaña con sectores de siembra de distinta edad. Por ello se recomienda una intensidad del 3 % en la línea base: en 100 ha, 24 parcelas cumplen la meta de supervivencia con una desviación de hasta 19 puntos y la de altura con un CV de hasta 47 %. Si se conserva el 2 %, la meta alcanzable es de ±10 puntos, que 16 parcelas cumplen con una desviación de hasta 18 puntos.')
    d.anexo_sub('Estratificación en terrenos de montaña.')
    d.p('La estratificación divide el área de muestreo en estratos internamente más homogéneos, lo que reduce la varianza de las estimaciones para un mismo esfuerzo de muestreo (FAO, s. f.; Brack y Wood, 1998). Dentro de cada estrato se mantiene la malla sistemática con arranque aleatorio, que distribuye las parcelas sobre todo el terreno y evita su concentración en sitios de fácil acceso (FAO, s. f.).')
    d.p('El criterio principal de estratificación es la cohorte de siembra. Los individuos de cada cohorte difieren en edad, y con ella en altura, supervivencia y exposición acumulada a los agentes de daño; además, cada sector de siembra tiene condiciones de sitio y una historia de manejo propias. Cada cohorte se trata como un estrato, con sus propias parcelas y su propio calendario de evaluación (numeral 7). Las cohortes nuevas ingresan al monitoreo con su línea base, una vez concluida la siembra.')
    d.p('Dentro de cada estrato, las condiciones del terreno también varían. Con la altitud disminuyen la temperatura y aumenta la frecuencia de heladas; la exposición de la ladera modifica la radiación solar recibida y la evaporación del suelo, y la pendiente influye en la retención de humedad y en la erosión. La disminución de la presión atmosférica con la altitud tiene un efecto menor sobre las plantas que la temperatura, la radiación y la disponibilidad de agua, por lo que conviene analizar esos factores de forma explícita y no la altitud como variable única (Körner, 2007). Subdividir cada cohorte por altitud o exposición dejaría muy pocas parcelas por estrato; por ello, estas variables se obtienen para cada parcela desde el SIG y el modelo digital de elevación, y se emplean como covariables en el análisis.')
    d.p('Con una malla de espaciamiento uniforme, cada estrato recibe parcelas en proporción a su área sembrada (asignación proporcional). Se recomienda un mínimo de 8 parcelas por estrato para estimar su variabilidad. La supervivencia del predio se estima como el promedio de los estratos ponderado por su área sembrada.')
    d.anexo_sub('Confirmación con la línea base.')
    d.pasos([
        'Con los datos de la línea base, calcular para cada estrato la supervivencia y la altura media por parcela y su desviación estándar entre parcelas.',
        'Calcular con la fórmula de este anexo el número de parcelas que requiere cada estrato para cumplir la meta de precisión.',
        'Si un estrato requiere más parcelas de las instaladas, agregarlas en ese estrato sobre la misma malla, en nodos intermedios, e identificarlas como parcelas adicionales.',
        'Si un estrato tiene más parcelas de las requeridas, conservarlas todas, ya que son permanentes y la serie temporal pierde valor si se eliminan.',
        'Repetir el cálculo al cierre del segundo año, cuando la frecuencia pasa a ser anual.',
    ])
    d.nota('Importante:', 'ninguna parcela se reubica en un sitio de acceso más fácil. Si una parcela no puede evaluarse, se registra la causa; trasladar parcelas hacia sitios accesibles sesga las estimaciones hacia las zonas de menor pendiente o mejor mantenidas.')


if __name__ == '__main__':
    construir(contenido, os.path.join(DOCUMENTOS, 'Instructivo_monitoreo_parcelas.docx'))
