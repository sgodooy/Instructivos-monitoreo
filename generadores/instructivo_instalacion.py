#!/usr/bin/env python3
"""Instructivo técnico de operación: planeación e instalación de parcelas permanentes de monitoreo.

Uso: python3 generadores/instructivo_instalacion.py
Escribe documentos/Instructivo_instalacion_parcelas.docx.
"""
import os

from formato import DOCUMENTOS, construir


MONITOREO = 'instructivo de monitoreo de parcelas permanentes (Aguas de Manizales, 2026)'


def contenido(d):
    d.titulo()

    d.h1('OBJETIVO')
    d.p('Estandarizar la planeación y la instalación de las parcelas permanentes de monitoreo en las áreas de restauración ecológica por nucleación aplicada: la recopilación de la información de la siembra, la delimitación del marco de muestreo, la estratificación, el cálculo del tamaño de muestra, el diseño de la malla de muestreo en el sistema de información geográfica (SIG), la materialización de las parcelas en campo, la marcación inicial de los individuos y la evaluación de línea base. Con ello se busca que toda siembra nueva cuente desde su inicio con un diseño de muestreo objetivo, documentado y reproducible, y que las parcelas queden instaladas de forma homogénea en todos los predios, de modo que el monitoreo posterior produzca estimaciones comparables y con una precisión conocida.')

    d.h1('ALCANCE')
    d.p('Aplica a las siembras de restauración por nucleación en los predios bajo gestión del área de Recurso Hídrico de Aguas de Manizales S.A.S. E.S.P. - BIC, tanto a las siembras nuevas como a las existentes que aún no cuenten con parcelas de monitoreo. Cubre desde la solicitud de la información de la siembra hasta la entrega de las parcelas instaladas, con su línea base y su documentación. La ejecución de las campañas de monitoreo posteriores se rige por el ' + MONITOREO + '.')

    d.h1('RESPONSABLES')
    d.vinetas([
        '**Profesional encargado del monitoreo (área de Recurso Hídrico):** solicitar y revisar la información de la siembra; delimitar el marco de muestreo; definir los estratos y el tamaño de muestra; diseñar la malla y ubicar las parcelas en el SIG; dirigir la instalación en campo; realizar la orientación, la numeración y el croquis de cada núcleo; coordinar la línea base, y documentar y entregar las parcelas instaladas.',
        '**Guardabosques asignados:** apoyar el trazado de las parcelas y la instalación de estacas y etiquetas bajo la dirección del profesional; ejecutar la línea base con el ' + MONITOREO + ', y recibir el croquis de cada núcleo para el mantenimiento de la marcación.',
        '**Ejecutor de la siembra (contratista o equipo propio):** entregar la información de la siembra descrita en el numeral 7.1, en los formatos y plazos que defina el área.',
        '**Coordinación del área:** aprobar la meta de precisión, la intensidad de muestreo y el calendario de campañas de cada predio.',
    ])

    d.h1('DEFINICIONES')
    d.p('Se aplican las definiciones del ' + MONITOREO + '. Para este instructivo se agregan las siguientes:', sig=True)
    for t, x in [
        ('Asignación proporcional', 'distribución de las parcelas entre los estratos en proporción al área de cada uno. Con una malla de espaciamiento uniforme se obtiene de forma automática.'),
        ('Croquis del núcleo', 'esquema a mano alzada o digital que representa la posición y el número de cada individuo del núcleo, con la dirección del norte. Permite reponer estacas perdidas sin error de identificación.'),
        ('Diseño de escritorio', 'ubicación preliminar de las parcelas en el SIG, previa a su verificación y materialización en campo.'),
        ('Error admisible', 'semiamplitud máxima aceptada del intervalo de confianza de una estimación, expresada en las unidades de la variable o en porcentaje de la media.'),
        ('Espaciamiento de la malla', 'distancia entre nodos contiguos de la malla sistemática. Para una intensidad de muestreo f y un área de parcela a, el espaciamiento es d = √(a ÷ f).'),
        ('Intensidad de muestreo', 'proporción del área del marco de muestreo cubierta por las parcelas, expresada en porcentaje.'),
        ('Lista de reserva', 'secuencia de nodos de un estrato, ordenada al azar en el escritorio, de la que se toma el reemplazo de una parcela que no puede instalarse por razones de seguridad.'),
        ('Modelo digital de elevación (MDE)', 'representación ráster de la altitud del terreno, a partir de la cual se derivan la pendiente y la exposición de cada parcela.'),
        ('Nodo', 'intersección de la malla sistemática que define la posición preliminar del centro de una parcela.'),
        ('Semilla aleatoria', 'número con el que se generan los valores aleatorios del arranque de la malla y de la lista de reserva. Su registro permite reproducir el diseño.'),
    ]:
        d.p(f'**{t}:** {x}')

    d.h1('MATERIALES Y EQUIPOS')
    d.p('Para la planeación y la instalación se requieren los siguientes elementos:', sig=True)
    d.tabla([3400, 5438], [
        ['Elemento', 'Uso'],
        ['SIG de escritorio (por ejemplo, QGIS)', 'Delimitación del marco, cálculo de áreas, diseño de la malla y registro de las parcelas.'],
        ['Polígono de la siembra, imagen satelital reciente y MDE', 'Marco de muestreo, verificación de escritorio y derivación de pendiente y exposición.'],
        ['Receptor GPS o celular con GPS, con las parcelas cargadas', 'Navegación al nodo y georreferenciación del centro de la parcela y de cada núcleo.'],
        ['Brújula', 'Orientación de la parcela y ubicación del norte para la numeración de los individuos.'],
        ['Cinta métrica de 50 m y jalones', 'Trazado de la parcela y medición de distancias horizontales.'],
        ['Clinómetro o aplicación de inclinómetro', 'Medición de la pendiente para la corrección de distancias.'],
        ['Estacas, etiquetas resistentes a la humedad y a la radiación solar, y marcador permanente', 'Marcación de los 56 individuos de cada parcela, con repuestos.'],
        ['Plantilla de croquis, ficha de instalación y ficha de campo de monitoreo', 'Registro de la instalación (Anexo A) y de la línea base.'],
        ['Cámara fotográfica o celular con cámara', 'Fotografía de cada núcleo y del croquis.'],
        ['Equipo de protección personal para páramo', 'Seguridad del personal en campo.'],
    ])

    d.h1('SEGURIDAD EN CAMPO')
    d.p('Se aplican las condiciones de suspensión y las medidas de bajo impacto del ' + MONITOREO + '. Durante la instalación se tienen en cuenta además las siguientes medidas:', sig=True)
    d.vinetas([
        'Transportar las estacas en haces amarrados y las herramientas en fundas, para evitar lesiones en el desplazamiento por laderas.',
        'No instalar parcelas en sitios con pendiente o terreno que impidan un desplazamiento seguro; estos casos se tratan según el numeral 8.1.',
        'Clavar las estacas sin golpear ni pisar los individuos y sin afectar su sistema radicular.',
    ])

    d.h1('PLANEACIÓN DEL MONITOREO')
    d.p('La planeación se realiza en el escritorio, antes de ir a campo, para cada predio y cada sector de siembra. Sus productos son el marco de muestreo, los estratos, el número de parcelas, la malla con las parcelas ubicadas y la lista de reserva.')

    d.h2('Información de la siembra')
    d.p('**Objetivo:** contar con la información necesaria para delimitar el marco de muestreo y definir los estratos.')
    d.p('**Frecuencia:** en cada siembra nueva, al terminar la siembra de cada sector.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Solicitar al ejecutor de la siembra el polígono del área efectivamente sembrada, en formato de capa vectorial (shapefile o GeoPackage) y en el sistema de referencia oficial de Colombia (MAGNA-SIRGAS).',
        'Solicitar la fecha de siembra de cada sector, el número de núcleos, el número de individuos sembrados por núcleo, la lista de especies con su posición en el núcleo (centro o borde), la ubicación de las plantas de control y el registro de resiembras.',
        'Verificar la consistencia de la información: que el área del polígono corresponda al número de núcleos sembrados según la densidad de diseño (22,5 núcleos por hectárea) y que las fechas permitan identificar las cohortes.',
        'Registrar las inconsistencias y resolverlas con el ejecutor antes de continuar.',
    ])
    d.nota('Importante:', 'conviene incluir esta información como entregable obligatorio en los contratos o planes de siembra. Si el polígono no está disponible, el profesional lo digitaliza sobre imagen satelital reciente y lo ajusta en campo con GPS, y registra en el SIG el origen y la fecha de la delimitación.')

    d.h2('Marco de muestreo y estratos')
    d.p('**Objetivo:** delimitar el área sobre la que se distribuyen las parcelas y dividirla en estratos homogéneos.')
    d.p('**Frecuencia:** en cada siembra nueva.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Cargar el polígono de siembra en el SIG, en una proyección cartográfica plana, y calcular su área en hectáreas.',
        'Excluir del polígono el bosque remanente, los drenajes, las vías y las áreas sin siembra, con apoyo de la imagen satelital. El resultado es el marco de muestreo.',
        'Dividir el marco en estratos según la cohorte de siembra: un estrato por sector sembrado en una misma campaña.',
        'Calcular el área de cada estrato y derivar del MDE la altitud, la pendiente y la exposición, que se usarán como covariables en el análisis.',
    ])
    d.nota('Criterio técnico:', 'la estratificación reduce la varianza de las estimaciones para un mismo esfuerzo de muestreo (FAO, s. f.; Brack y Wood, 1998). La cohorte es el criterio principal porque los individuos de distinta edad difieren en altura, supervivencia y exposición acumulada a daños. La altitud, la pendiente y la exposición se tratan como covariables, ya que sus efectos sobre las plantas actúan a través de la temperatura, la radiación y el agua disponible (Körner, 2007), y subdividir por ellas dejaría pocos individuos por estrato.')

    d.h2('Tamaño de muestra')
    d.p('**Objetivo:** definir el número de parcelas de cada estrato.')
    d.p('**Frecuencia:** en cada siembra nueva, y de nuevo con los datos de la línea base.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Aplicar la intensidad de muestreo aprobada por la coordinación del área, con un mínimo del 2 % del área sembrada (Aguas de Manizales, s. f.). Se recomienda el 3 % en la línea base, por las razones del Anexo B del ' + MONITOREO + '.',
        'Calcular el número de parcelas de cada estrato como n = f × A ÷ 0,125, donde f es la intensidad, A el área del estrato en hectáreas y 0,125 ha el área de una parcela, y redondear al entero superior.',
        'Verificar que cada estrato tenga al menos 8 parcelas. Si un estrato no las alcanza, aumentar su número hasta 8, reduciendo el espaciamiento de la malla en ese estrato.',
    ])
    d.tabla([2200, 2200, 2219, 2219], [
        ['Área del estrato', 'Parcelas al 2 %', 'Parcelas al 3 %', 'Mínimo aplicado'],
        ['10 ha', '2', '3', '8'],
        ['25 ha', '4', '6', '8'],
        ['50 ha', '8', '12', '12 (al 3 %)'],
        ['100 ha', '16', '24', '24 (al 3 %)'],
    ])
    d.nota('Criterio técnico:', 'el tamaño de muestra se determina por la precisión requerida, n = (t × s ÷ E)², y no por la fracción del área (Cochran, 1977; Viani et al., 2018). La parcela es la unidad de muestreo porque los individuos de un núcleo están correlacionados (Kish, 1965). Con menos de 8 parcelas por estrato, la estimación de su variabilidad es poco confiable y el valor de t al 95 % crece de forma marcada.')

    d.h2('Diseño de la malla en el SIG')
    d.p('**Objetivo:** ubicar las parcelas de forma objetiva, con cobertura de todo el marco de muestreo.')
    d.p('**Frecuencia:** en cada siembra nueva.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Calcular el espaciamiento de la malla, d = √(a ÷ f), con a = 1.250 m² y f la intensidad: unos 250 m para el 2 % y 204 m para el 3 %. En un estrato al que se le aumentaron las parcelas, d = √(A ÷ n), con A en metros cuadrados.',
        'Generar dos números aleatorios entre 0 y 1, por ejemplo con la función ALEATORIO de una hoja de cálculo, y registrar sus valores como semilla del diseño. Multiplicarlos por d para obtener el desplazamiento de la malla en el eje este y en el eje norte.',
        'Trazar la malla sobre el marco de muestreo y conservar los nodos que caen dentro de él (Figura 1). Si el número de nodos de un estrato difiere del calculado, ajustar d en pequeños incrementos y repetir.',
        'Eliminar sin reemplazo los nodos que caen en bosque remanente, drenajes, vías o áreas sin siembra.',
        'Ordenar al azar los nodos sobrantes de una malla más densa del mismo estrato para conformar su lista de reserva.',
        'Asignar a cada parcela un código consecutivo dentro del predio (P01, P02…), de norte a sur y de oeste a este, y orientar su lado mayor según la curva de nivel derivada del MDE.',
        'Exportar las parcelas y la lista de reserva a un formato legible por el GPS (GPX o KML) y elaborar la tabla de parcelas con código, estrato, coordenadas del nodo y orientación.',
    ])
    d.figura('malla-muestreo.png', 'Malla sistemática con arranque aleatorio sobre el marco de muestreo de un predio con tres sectores de siembra. Los nodos que caen en bosque remanente, drenajes, vías o áreas sin siembra se eliminan sin reemplazo.', 15.5)
    d.nota('Criterio técnico:', 'la malla sistemática con arranque aleatorio da a todos los puntos del marco la misma probabilidad de ser muestreados, distribuye las parcelas sobre todo el terreno y evita su concentración en sitios de fácil acceso (FAO, s. f.). Eliminar los nodos que caen fuera del marco es correcto porque esas áreas no pertenecen a la población objetivo. El registro de la semilla permite reproducir o auditar el diseño.')

    d.h2('Verificación de escritorio')
    d.p('**Objetivo:** detectar antes de ir a campo los nodos que no corresponden al área sembrada.')
    d.p('**Frecuencia:** en cada siembra nueva, después del diseño de la malla.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Revisar cada nodo sobre la imagen satelital a una escala de 1:2.000 o mayor.',
        'Como apoyo, aplicar una máscara de vegetación densa calculada sobre la imagen, a partir de los píxeles de baja reflectancia y dominancia del verde, y revisar las parcelas con más de 20 % de su superficie dentro de ella.',
        'Registrar en la tabla de parcelas los nodos eliminados y la causa.',
    ])

    d.h1('INSTALACIÓN EN CAMPO')
    d.p('La instalación materializa en campo las parcelas del diseño de escritorio y se realiza una sola vez por parcela, bajo la dirección del profesional encargado. Se recomienda instalar las parcelas de un estrato en una misma campaña y hacer la línea base en la misma visita.')

    d.h2('Localización del nodo')
    d.p('**Objetivo:** ubicar en el terreno el punto del diseño a partir del cual se instala la parcela.')
    d.p('**Frecuencia:** una vez por parcela.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Navegar con el GPS hasta las coordenadas del nodo y registrar la precisión indicada por el equipo.',
        'Verificar que el nodo esté dentro del área sembrada. Si en campo resulta estar en bosque remanente, en un drenaje o en un área sin siembra, eliminarlo sin reemplazo y registrar la causa.',
        'Si el nodo está en el área sembrada pero la parcela no puede instalarse por razones de seguridad, como un escarpe o un terreno inestable, reemplazarlo por el primer nodo disponible de la lista de reserva del mismo estrato y registrar la causa (Aguas de Manizales, s. f.).',
    ])
    d.nota('Importante:', 'el reemplazo solo procede por seguridad y siempre desde la lista de reserva. Elegir un sitio por su facilidad de acceso o por su buen estado sesga las estimaciones hacia las zonas mejor establecidas.')

    d.h2('Selección de los núcleos')
    d.p('**Objetivo:** identificar los dos núcleos que conforman la parcela mediante una regla objetiva.')
    d.p('**Frecuencia:** una vez por parcela.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Identificar el núcleo cuyo centro está más cerca del nodo: es el núcleo 1 de la parcela (Figura 2).',
        'Identificar sus dos vecinos en la misma fila y elegir uno al azar, por ejemplo con una moneda: es el núcleo 2.',
        'Verificar que los dos núcleos estén completos y contar los individuos de cada uno, vivos, muertos y sitios de siembra sin individuo. Contrastar el conteo con el registro de siembra.',
        'Si un núcleo no tiene vecino en la misma fila, por ejemplo en el borde del área sembrada, tomar el vecino de la fila contigua más cercano y registrar el ajuste.',
    ])
    d.figura('seleccion-nucleos.png', 'Selección de los núcleos de la parcela: el núcleo más cercano al nodo y uno de sus vecinos de fila, elegido al azar.', 15.5)
    d.nota('Criterio técnico:', 'tomar el núcleo más cercano al nodo da a cada núcleo una probabilidad de selección proporcional al área que tiene más cerca que cualquier otro. En una siembra de distribución regular esa área es casi igual para todos los núcleos, por lo que la selección es prácticamente equiprobable. El sorteo del vecino evita escoger el núcleo en mejor estado.')

    d.h2('Trazado y georreferenciación de la parcela')
    d.p('**Objetivo:** materializar la parcela de 25 × 50 m y registrar su posición.')
    d.p('**Frecuencia:** una vez por parcela.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Medir con la brújula el rumbo de la línea que une los centros de los dos núcleos; ese rumbo define la orientación del lado mayor de la parcela.',
        'Trazar con cinta y jalones un rectángulo de 25 × 50 m centrado entre los dos núcleos, con el lado mayor en el rumbo medido (Figura 3). Las distancias son horizontales: en ladera, la distancia sobre el terreno se obtiene dividiendo la distancia horizontal entre el coseno de la pendiente; con 20°, 50 m horizontales equivalen a 53,2 m sobre el terreno (ver la tabla de corrección por pendiente a continuación).',
        'Verificar que los dos núcleos queden completos dentro del rectángulo. Si no caben, ajustar las dimensiones al mínimo que los contenga y registrar el ajuste.',
        'Registrar con el GPS la posición del centro de la parcela y del centro de cada núcleo, promediando las lecturas durante al menos un minuto en cada punto, y anotar la precisión.',
        'Registrar en la ficha de instalación el rumbo del lado mayor y la pendiente medida.',
    ])
    d.p('Corrección de distancias por pendiente: distancia sobre el terreno que corresponde a cada distancia horizontal de la parcela.', sig=True)
    d.tabla([2200, 2200, 2200, 2238], [
        ['Pendiente', 'Factor (1 ÷ coseno)', 'Lado de 25 m', 'Lado de 50 m'],
        ['10°', '1,015', '25,4 m', '50,8 m'],
        ['15°', '1,035', '25,9 m', '51,8 m'],
        ['20°', '1,064', '26,6 m', '53,2 m'],
        ['25°', '1,103', '27,6 m', '55,2 m'],
        ['30°', '1,155', '28,9 m', '57,7 m'],
    ])
    d.figura('plano-parcela.png', 'Parcela permanente de 25 × 50 m centrada entre dos núcleos contiguos de una misma fila. Medidas de diseño, por verificar en campo.', 15.5)
    d.p('El trazado es temporal: la parcela no lleva estacas en los vértices, y su identificación permanente son los dos núcleos y la marcación de sus individuos. Los vértices pueden reconstruirse en cualquier momento a partir de los centros de los núcleos, el rumbo y las dimensiones registradas.')

    d.h2('Numeración y marcación de los individuos')
    d.p('**Objetivo:** asignar a cada individuo un número y un código permanentes, siguiendo una regla única para todos los núcleos.')
    d.p('**Frecuencia:** una vez por núcleo.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Ubicar el norte con la brújula desde el centro del núcleo.',
        'Identificar en el anillo externo el individuo más cercano al norte: es el individuo 1.',
        'Numerar en sentido horario los individuos del anillo externo; luego, los del anillo intermedio, y por último, los del centro, iniciando cada anillo por el individuo más cercano al norte (Figura 4). Los sitios de siembra sin individuo también reciben número.',
        'Instalar junto a cada individuo una estaca, a la misma distancia y en la misma orientación respecto al tallo, sin afectar el sistema radicular.',
        'Rotular cada estaca con el código del individuo, [predio]-P[parcela]-N[núcleo]-I[individuo], en una etiqueta resistente a la humedad y a la radiación solar.',
        'Registrar la posición de cada individuo (centro, borde o fuera del núcleo) según el registro de siembra.',
    ])
    d.figura('numeracion-nucleo.png', 'Numeración de los 28 individuos de un núcleo por anillos, en sentido horario desde el individuo más cercano al norte, y punto de toma de la fotografía del núcleo.', 15.5)
    d.nota('Criterio técnico:', 'el protocolo del área establece la numeración desde el individuo más cercano al norte y en sentido horario (Aguas de Manizales, s. f.). La numeración por anillos aplica esa regla de forma reproducible en núcleos de varias filas. Numerar los sitios de siembra sin individuo conserva el total de individuos establecidos, necesario para calcular la supervivencia.')

    d.h2('Croquis del núcleo')
    d.p('**Objetivo:** documentar la posición de cada individuo para reponer estacas sin error de identificación.')
    d.p('**Frecuencia:** una vez por núcleo; se actualiza si se reubica una estaca.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Dibujar en la plantilla de croquis la posición aproximada de cada individuo con su número, la dirección del norte y la posición del individuo 1.',
        'Anotar referencias fijas cercanas, como rocas, cercas o árboles aislados, con su dirección y distancia aproximadas desde el centro del núcleo.',
        'Fotografiar el croquis y el núcleo desde el individuo 1 hacia el centro.',
        'Entregar copia del croquis a los guardabosques asignados al monitoreo de la parcela.',
    ])

    d.h2('Línea base')
    d.p('**Objetivo:** registrar la condición inicial de los individuos, contra la que se comparan las campañas siguientes.')
    d.p('**Frecuencia:** una vez por parcela, al terminar la instalación.')
    d.etiqueta('Pasos operativos:')
    d.pasos([
        'Realizar la evaluación completa de los dos núcleos según el numeral 9 del ' + MONITOREO + ', en la misma visita de la instalación o lo antes posible.',
        'Registrar el número de individuos establecidos de cada núcleo, que será la base del cálculo de la supervivencia.',
        'Programar las campañas siguientes del estrato en los meses fijados para él.',
    ])
    d.nota('Criterio técnico:', 'se recomienda hacer la línea base dentro del mes siguiente a la terminación de la siembra del sector. Así se registra la altura inicial de cada individuo antes de que se acumule crecimiento, y la mortalidad por trasplante queda reflejada en la primera campaña semestral.')

    d.h1('DOCUMENTACIÓN Y ENTREGA')
    d.p('Al terminar la instalación de un estrato, el profesional encargado consolida y archiva la siguiente información:', sig=True)
    d.vinetas([
        'Capa SIG de parcelas actualizada con las posiciones reales del centro de cada parcela y de cada núcleo, que reemplazan a las del diseño de escritorio.',
        'Tabla de parcelas con código, estrato, cohorte, coordenadas, precisión, rumbo, pendiente, altitud, exposición, fecha de instalación y ajustes realizados.',
        'Registro de nodos eliminados y reemplazados, con su causa.',
        'Fichas de instalación (Anexo A), croquis y fotografías de cada núcleo.',
        'Fichas de línea base.',
        'Semilla del diseño y parámetros de la malla: intensidad, espaciamiento y desplazamiento.',
    ])
    d.nota('Importante:', 'esta documentación es la que permite reconstruir el diseño, auditar la selección de las parcelas y reubicarlas si se pierde la marcación. Se archiva en el repositorio del área con la fecha y el responsable.')

    d.h1('INCORPORACIÓN DE NUEVAS SIEMBRAS Y AJUSTE DEL DISEÑO')
    d.vinetas([
        'Cada siembra nueva, en el mismo predio o en otro, se incorpora como un estrato nuevo, con su propia planeación según este instructivo y su propio calendario de campañas.',
        'Con los datos de la línea base de cada estrato se recalcula el número de parcelas necesario para la meta de precisión. Si se requieren más, se agregan en nodos intermedios de la misma malla y se identifican como parcelas adicionales; las ya instaladas se conservan.',
        'Una parcela afectada por un evento, como un incendio o un movimiento en masa, no se reemplaza: sus datos registran el efecto del evento y forman parte de la estimación.',
        'Una parcela no se reubica ni se reinstala en otro sitio una vez hecha su línea base.',
    ])

    d.h1('REFERENCIAS')
    for r in [
        'Aguas de Manizales S.A.S. E.S.P. BIC, Área de Recurso Hídrico. (s. f.). *Protocolo de monitoreo forestal: parcelas permanentes de seguimiento en zona de páramo* [Documento técnico de uso interno].',
        'Aguas de Manizales S.A.S. E.S.P. BIC, Área de Recurso Hídrico. (2026). *Instructivo técnico de operación: monitoreo de parcelas permanentes en áreas de restauración por nucleación* [Documento técnico de uso interno].',
        'Brack, C. L. y Wood, G. B. (1998). *Forest mensuration: Measuring trees, stands and forests for effective forest management*. Australian National University. [https://fennerschool-associated.anu.edu.au/mensuration/BrackandWood1998/SAMPLE1.HTM](https://fennerschool-associated.anu.edu.au/mensuration/BrackandWood1998/SAMPLE1.HTM)',
        'Cochran, W. G. (1977). *Sampling techniques* (3.ª ed.). John Wiley & Sons.',
        'FAO. (s. f.). *Sustainable forest management toolbox: Forest inventory*. Organización de las Naciones Unidas para la Alimentación y la Agricultura. [https://www.fao.org/sustainable-forest-management-toolbox/modules/forest-inventory/](https://www.fao.org/sustainable-forest-management-toolbox/modules/forest-inventory/)',
        'Kish, L. (1965). *Survey sampling*. John Wiley & Sons.',
        "Körner, C. (2007). The use of 'altitude' in ecological research. *Trends in Ecology & Evolution, 22*(11), 569–574. [https://doi.org/10.1016/j.tree.2007.09.006](https://doi.org/10.1016/j.tree.2007.09.006)",
        'Viani, R. A. G. et al. (2018). Monitoring young tropical forest restoration sites: How much to measure? *Tropical Conservation Science, 11*. [https://doi.org/10.1177/1940082918780916](https://doi.org/10.1177/1940082918780916)',
    ]:
        d.referencia(r)

    d.espacio()
    d.anexo('ANEXO A.  FICHA DE INSTALACIÓN')
    d.p('Se diligencia una ficha por parcela durante la instalación, con los siguientes campos:', sig=True)
    d.tabla([3400, 5438], [
        ['Campo', 'Contenido'],
        ['Predio, estrato y cohorte', 'Nombre y código del predio, estrato y fecha de siembra del sector.'],
        ['Código de la parcela', 'Código asignado en el diseño (P01, P02…), o del nodo de reserva que lo reemplaza.'],
        ['Fecha y responsables', 'Fecha de instalación, profesional encargado y guardabosques de apoyo.'],
        ['Nodo del diseño', 'Coordenadas del nodo y precisión del GPS al llegar.'],
        ['Nodo eliminado o reemplazado', 'Causa y nodo de reserva usado, si aplica.'],
        ['Núcleos', 'Núcleo 1 (más cercano al nodo) y núcleo 2 (vecino sorteado), con el resultado del sorteo.'],
        ['Individuos establecidos', 'Por núcleo: vivos, muertos y sitios de siembra sin individuo; comparación con el registro de siembra.'],
        ['Centro de la parcela y de los núcleos', 'Coordenadas promediadas y precisión.'],
        ['Rumbo y pendiente', 'Rumbo del lado mayor y pendiente medida.'],
        ['Dimensiones', '25 × 50 m o dimensiones ajustadas y su causa.'],
        ['Croquis y fotografías', 'Croquis de cada núcleo y nombres de los archivos de las fotografías.'],
        ['Observaciones', 'Acceso, referencias fijas y cualquier ajuste respecto al diseño.'],
    ])
    d.anexo('ANEXO B.  LISTA DE VERIFICACIÓN DE LA PLANEACIÓN')
    d.tabla([600, 4238, 2400, 1600], [
        ['N.°', 'Actividad', 'Producto', 'Responsable'],
        ['1', 'Solicitar y revisar la información de la siembra (numeral 7.1).', 'Polígono y registro de siembra validados', 'Profesional'],
        ['2', 'Delimitar el marco de muestreo y los estratos (numeral 7.2).', 'Capa del marco y tabla de estratos', 'Profesional'],
        ['3', 'Aprobar la intensidad de muestreo y la meta de precisión.', 'Decisión registrada', 'Coordinación'],
        ['4', 'Calcular el número de parcelas por estrato (numeral 7.3).', 'Tabla de tamaño de muestra', 'Profesional'],
        ['5', 'Diseñar la malla y la lista de reserva (numeral 7.4).', 'Capa de parcelas, semilla y lista de reserva', 'Profesional'],
        ['6', 'Verificar los nodos en el escritorio (numeral 7.5).', 'Registro de nodos eliminados', 'Profesional'],
        ['7', 'Programar la instalación y el calendario de campañas.', 'Calendario aprobado', 'Coordinación'],
        ['8', 'Instalar las parcelas y hacer la línea base (numeral 8).', 'Fichas de instalación y de línea base', 'Profesional y guardabosques'],
        ['9', 'Consolidar y archivar la documentación (numeral 9).', 'Capa SIG final y archivo', 'Profesional'],
    ])


if __name__ == '__main__':
    construir(
        contenido,
        os.path.join(DOCUMENTOS, 'borradores', 'Instructivo_instalacion_parcelas_v2.docx'),
        titulo='INSTRUCTIVO TÉCNICO DE OPERACIÓN',
        subtitulo='Planeación e instalación de parcelas permanentes de monitoreo en áreas de restauración por nucleación',
        encabezado='Instructivo técnico de operación · Instalación de parcelas de monitoreo · Recurso Hídrico, Aguas de Manizales',
    )
