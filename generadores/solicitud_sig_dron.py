#!/usr/bin/env python3
"""Solicitud de concepto técnico al área SIG sobre el uso del dron en el monitoreo de siembras (borrador v1).

Uso: python3 generadores/solicitud_sig_dron.py
Escribe documentos/borradores/Solicitud_concepto_SIG_dron_v1.docx.
"""
import os

from formato import DOCUMENTOS, construir

SALIDA = os.path.join(DOCUMENTOS, 'borradores')
RESP = 'Sí / Con ajustes / No'


def contenido(d):
    d.titulo()

    d.p('**Para:** Área SIG, Aguas de Manizales')
    d.p('**De:** Área de Recurso Hídrico, monitoreo de áreas de restauración')
    d.p('**Asunto:** concepto técnico sobre el uso del dron Autel EVO II Pro RTK en el monitoreo de siembras de restauración', antes=0)

    d.h1('CONTEXTO')
    d.p('El área de Recurso Hídrico está preparando el monitoreo de las siembras de restauración por nucleación en los predios Barcelona y Playa Larga (unas 100 ha sembradas entre 3.300 y 3.700 m s. n. m.) y un instructivo general para siembras futuras. El monitoreo se hace en parcelas permanentes con plantas marcadas. Nos interesa saber si el dron del área SIG puede complementarlo, y en qué condiciones.')
    d.p('Las siembras están en ladera, con pendientes que en campo se estiman cercanas a 30° en los sectores más fuertes; el modelo de elevación SRTM da promedios de 13° en Barcelona y 21° en Playa Larga, con máximos de 30°. Las plántulas superan en parte los 30 cm de altura, pero son delgadas y de poco follaje, y crecen entre pajonal.')

    d.h1('QUÉ HEMOS REVISADO')
    d.vinetas([
        'Según la ficha técnica del equipo, la cámara es RGB con sensor de 1 pulgada y 20 MP (5.472 × 3.648 píxeles) y campo de visión de 82°. Con esos datos estimamos un tamaño de píxel en el suelo de unos 0,5 cm a 20 m de altura y de 0,8 cm a 30 m. Agradecemos que confirmen o corrijan este cálculo.',
        'Los estudios con drones detectan bien las plántulas con copa amplia y pierden las pequeñas o delgadas: Feduck et al. (2018) detectaron el 76 % de coníferas de 5 a 35 cm volando a 15 m con píxeles de 0,3 cm; Fromm et al. (2019) detectaron casi todas las plántulas de más de 60 cm de copa, pero menos las de copa menor a 30 × 30 cm, y la precisión bajó al aumentar la altura de vuelo.',
        'Un vuelo plano a baja altura no es seguro en ladera: con 30° el terreno sube unos 14 m en los 25 m de ancho de una parcela. La app Autel Explorer tiene un modo de misión de ladera (Slope) que vuela paralelo al terreno, publicado para la serie V3 con firmware actualizado.',
        'La ficha del equipo indica un rango de operación de 0 a 40 °C. En madrugadas de páramo la temperatura puede bajar de 0 °C.',
    ])

    d.h1('PROPUESTAS Y PREGUNTAS')
    d.p('Para cada propuesta, les pedimos marcar si es viable y anotar las condiciones o la alternativa que recomiendan.', sig=True)
    d.tabla([2700, 2900, 1200, 2038], [
        ['Propuesta', 'Pregunta al área SIG', '¿Viable?', 'Observaciones del área SIG'],
        ['1. Ortomosaico de las áreas sembradas a 60–80 m para obtener el polígono de las 100 ha.', '¿Pueden volarlo por sectores o con seguimiento del terreno? ¿Con qué software planean y procesan?', RESP, ''],
        ['2. Vuelos por parcela a 15–20 m sobre el terreno con misión de ladera.', '¿Qué versión y firmware tiene el equipo (comprado en 2023)? ¿Tiene disponible la misión Slope?', RESP, ''],
        ['3. Calibración en el piloto: volar 2 parcelas y comparar las plántulas detectadas con el conteo en campo.', '¿Pueden acompañar una jornada del piloto? ¿Cuánto tiempo de vuelo y de procesamiento requiere?', RESP, ''],
        ['4. Vuelos repetidos una vez al año sobre los mismos sitios para medir la cobertura de los núcleos.', '¿Es confiable la función de repetir misión con RTK? ¿Hay base RTK propia o acceso a una red de corrección en la zona?', RESP, ''],
        ['5. Modelo digital de superficie para estimar la altura de las plantas cuando superen el metro.', '¿Lo consideran viable con esta cámara en ladera y con pajonal?', RESP, ''],
        ['6. Operación en páramo por encima de 3.300 m.', '¿Qué restricciones de temperatura, viento y baterías aplican? ¿Quién pilotea y qué permisos se requieren?', RESP, ''],
        ['7. Entrega y almacenamiento de los productos.', '¿En qué formato y sistema de coordenadas entregan los productos y dónde quedan guardados?', RESP, ''],
    ])

    d.h1('QUÉ NECESITAMOS DE VUELTA')
    d.vinetas([
        'El concepto sobre cada propuesta, con las condiciones o alternativas que recomienden.',
        'Una estimación de tiempos y del calendario posible para los vuelos.',
        'Cualquier antecedente de vuelos ya hechos sobre los predios Barcelona y Playa Larga, que podría servir como línea base de cobertura.',
    ])
    d.p('Con su concepto, el instructivo general incluirá el dron como método complementario, con las condiciones que ustedes definan. Las parcelas en campo siguen siendo el método principal para la supervivencia, porque las plántulas actuales son pequeñas para detectarlas con confianza desde el aire.')

    d.h1('REFERENCIAS')
    for r in [
        'sUAS News. (22 de agosto de 2023). *EVO II V3 series update: How to plan a slope mission?* [https://www.suasnews.com/2023/08/evo-ii-v3-series-update-how-to-plan-a-slope-mission/](https://www.suasnews.com/2023/08/evo-ii-v3-series-update-how-to-plan-a-slope-mission/)',
        'Feduck, C., McDermid, G. J. y Castilla, G. (2018). Detection of coniferous seedlings in UAV imagery. *Forests, 9*(7), 432. [https://doi.org/10.3390/f9070432](https://doi.org/10.3390/f9070432)',
        'Fromm, M., Schubert, M., Castilla, G., Linke, J. y McDermid, G. (2019). Automated detection of conifer seedlings in drone imagery using convolutional neural networks. *Remote Sensing, 11*(21), 2585. [https://doi.org/10.3390/rs11212585](https://doi.org/10.3390/rs11212585)',
    ]:
        d.referencia(r)


if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    construir(contenido, os.path.join(SALIDA, 'Solicitud_concepto_SIG_dron_v1.docx'),
              titulo='SOLICITUD DE CONCEPTO TÉCNICO',
              subtitulo='Uso del dron en el monitoreo de siembras de restauración',
              encabezado='Solicitud de concepto técnico · Área SIG · Recurso Hídrico, Aguas de Manizales')
