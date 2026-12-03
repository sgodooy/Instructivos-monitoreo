#!/usr/bin/env python3
"""Propuesta de prueba piloto del monitoreo de parcelas.

Uso: python3 generadores/propuesta_piloto.py
Escribe documentos/Propuesta_piloto_monitoreo_parcelas.docx.
"""
import os

from formato import DOCUMENTOS, construir


def contenido(d):
    d.titulo()

    d.h1('OBJETIVO')
    d.p('Probar en campo, antes de la línea base, el método de monitoreo de las parcelas permanentes de restauración de los predios Barcelona y Playa Larga, para confirmar los supuestos del diseño, medir cuánto tiempo toma cada parcela y ajustar la ficha y el instructivo con datos reales.')

    d.h1('JUSTIFICACIÓN')
    d.p('El instructivo de monitoreo se construyó con el diseño de siembra, el protocolo del área y la literatura técnica. Varias de sus decisiones dependen de supuestos que solo se confirman en campo: que la siembra siga el diseño de núcleos, cuál es su densidad real, cuántos núcleos caben en una parcela de 25 × 50 m, que la ficha se entienda y que dos guardabosques califiquen igual una misma planta. Si alguno de esos supuestos falla durante la línea base, se pierden datos que no se pueden repetir, porque la línea base es la referencia de todas las visitas siguientes. Una prueba corta en pocas parcelas permite corregir a tiempo y con poco costo.')
    d.nota('Criterio técnico:', 'las escalas de vigor y de daño se califican a ojo. Para que los datos de distintos observadores se puedan sumar, hay que medir qué tanto coinciden. La medida usual para escalas ordenadas es el índice kappa ponderado (Cohen, 1968), y un valor de 0,61 o más se considera un acuerdo sustancial (Landis y Koch, 1977).')

    d.h1('ALCANCE')
    d.p('La prueba cubre cuatro parcelas ubicadas en las áreas ya sembradas, elegidas para representar las situaciones más distintas que se esperan:', sig=True)
    d.vinetas([
        'Una o dos parcelas en el sector sembrado en 2024 y una o dos en el sector sembrado en 2025.',
        'Al menos una parcela en ladera empinada y una en terreno de pendiente suave.',
        'Al menos una parcela en la zona donde la imagen satelital muestra un patrón de siembra distinto al del diseño, con platos de 3 a 4 m separados unos 7 m.',
    ])
    d.p('El sector que se siembra en 2026 no entra en la prueba porque su siembra está en curso. Las cuatro parcelas del piloto pueden quedar como parcelas definitivas si su ubicación coincide con la malla del diseño; si no, sus datos se usan solo para la prueba.')

    d.h1('QUÉ SE VERIFICA')
    d.p('Cada pregunta del piloto alimenta una decisión del monitoreo:', sig=True)
    d.tabla([3000, 3000, 2838], [
        ['Pregunta', 'Cómo se verifica', 'Decisión que habilita'],
        ['¿La siembra sigue el diseño de núcleos de 28 plantas a 2,5 m?', 'Contar las plantas de cada núcleo y medir el diámetro de los núcleos, la distancia entre plantas y la distancia entre bordes de núcleos.', 'Mantener o ajustar la regla de anclar la parcela a dos núcleos.'],
        ['¿Cuántas plantas por hectárea hay: 630, 1.360 o 1.630?', 'Contar todos los núcleos completos y todas las plantas que quedan dentro de los 25 × 50 m.', 'Densidad real para calcular la supervivencia, plantas por parcela y materiales de la línea base.'],
        ['¿Cuántos núcleos caben en 25 × 50 m?', 'Trazar la parcela en campo con cinta y estacas.', 'Mantener la parcela de 25 × 50 m o reducirla para que contenga dos núcleos completos.'],
        ['¿Cuánto tarda una parcela?', 'Anotar la hora de inicio y de fin de cada actividad.', 'Número de parcelas por jornada y calendario por sectores.'],
        ['¿La numeración por anillos funciona en campo?', 'Numerar los núcleos con la Figura 4 del instructivo.', 'Confirmar o simplificar la regla de numeración.'],
        ['¿La ficha se entiende y alcanza?', 'Diligenciarla completa y anotar dudas y casillas que faltan o sobran.', 'Ficha versión 5 y ajustes al instructivo.'],
        ['¿Dos guardabosques califican igual?', 'Calificar por separado las mismas 28 plantas y comparar.', 'Ajustar las descripciones de vigor y daño, y las fotos de referencia.'],
        ['¿Cuántas aves se registran en una visita?', 'Contar durante toda la visita, con hora de inicio y de fin.', 'Forma de registrar las aves.'],
        ['¿El acceso es seguro?', 'Recorrer el camino a cada parcela.', 'Rutas, tiempos de desplazamiento y condiciones para suspender.'],
    ])
    d.nota('Criterio técnico:', 'la densidad de la siembra no está confirmada. El diseño de núcleos dice 630 plantas por hectárea, el presupuesto que mencionó el operario usa cerca de 1.360 y también se ha hablado de 1.630. Una parcela de 25 × 50 m (0,125 ha) tendría unas 80 plantas con 630 por hectárea, unas 170 con 1.360 y unas 200 con 1.630, es decir, de 3 a 7 núcleos de 28 plantas. Marcar 170 o 200 plantas por parcela alarga mucho la línea base, así que el conteo del piloto define si la parcela se mantiene o se reduce para contener dos núcleos completos. Mientras llegan los documentos del contrato, el piloto marca y evalúa solo dos núcleos por parcela y cuenta el resto.')

    d.h1('PERSONAL, MATERIALES Y LOGÍSTICA')
    d.tabla([3400, 1500, 3938], [
        ['Elemento', 'Cantidad', 'Uso'],
        ['Profesional encargado del monitoreo', '1', 'Coordinar, registrar tiempos y dudas, y revisar las fichas.'],
        ['Guardabosques', '2', 'Diligenciar la ficha y hacer la calibración por separado.'],
        ['Transporte a los predios', 'Según la ruta', 'Desplazamiento a las parcelas.'],
        ['Fichas de campo impresas (versión 4)', '8', 'Cuatro parcelas, dos para la calibración y dos de reserva.'],
        ['Tarjeta de referencia de vigor y de daño', '2', 'Una por guardabosque.'],
        ['Estacas', '250', '224 plantas (4 parcelas × 2 núcleos × 28) y repuestos. Si la parcela se mantiene en 25 × 50 m y la densidad es de 1.360 o más, la línea base necesitará unas 200 por parcela.'],
        ['Etiquetas resistentes a la humedad y marcadores permanentes', '250 y 2', 'Código de cada planta.'],
        ['Cinta métrica de 30 m', '1', 'Diámetros de los núcleos, distancias y trazado de la parcela.'],
        ['Regla de 1 m o flexómetro', '2', 'Altura de las plantas; uno por guardabosque.'],
        ['Brújula', '1', 'Ubicar el norte para la numeración inicial, a cargo del profesional.'],
        ['Celular con cámara y GPS', '1', 'Fotos de los núcleos, fotos de referencia y punto del centro de cada parcela.'],
        ['Mapa impreso de las parcelas del piloto', '1', 'Ubicación de las cuatro parcelas sobre la imagen satelital.'],
    ])

    d.h1('PROCEDIMIENTO')
    d.pasos([
        'Elegir en el escritorio las cuatro parcelas según el alcance y ubicarlas en el mapa.',
        'En cada parcela, el profesional instala la parcela, cuenta todos los núcleos completos y todas las plantas que quedan dentro de ella, y hace la marcación inicial (numeración, estacas y croquis) de las plantas de dos núcleos completos; luego se sigue el instructivo de monitoreo completo y se anota la hora de inicio y de fin de cada actividad: ubicación y trazado, marcación, revisión de las plantas, crecimiento del núcleo, lo que llegó solo y cierre.',
        'En un núcleo de una de las parcelas, los dos guardabosques califican por separado el vigor, la fase y los tres daños de las 28 plantas, sin comentar entre ellos, y miden la altura de 10 de esas plantas.',
        'Tomar fotos de plantas que representen cada clase de vigor y de daño, para armar las tarjetas de referencia.',
        'Al final de cada día, anotar las dudas sobre la ficha, la numeración y la medición.',
        'Comparar las calificaciones de los dos guardabosques: porcentaje de coincidencia exacta y kappa ponderado. Si el kappa es menor que 0,61, revisar con ellos las descripciones y las fotos, y repetir la calibración en otro núcleo.',
        'Escribir el informe del piloto con los resultados y los ajustes propuestos.',
    ])

    d.h1('CRONOGRAMA Y TIEMPO')
    d.p('Los tiempos de esta tabla son estimaciones; medirlos es uno de los objetivos del piloto:', sig=True)
    d.tabla([2400, 4238, 2200], [
        ['Momento', 'Actividad', 'Tiempo estimado'],
        ['Preparación', 'Elegir las parcelas, imprimir fichas y mapas, marcar etiquetas y alistar materiales.', 'Medio día'],
        ['Campo, día 1', 'Dos parcelas, con marcación y calibración en una de ellas.', 'Una jornada'],
        ['Campo, día 2', 'Dos parcelas.', 'Una jornada'],
        ['Reserva', 'Un día por si el clima o el acceso obligan a suspender.', 'Una jornada'],
        ['Informe', 'Análisis de tiempos, calibración y ajustes.', 'Un día'],
    ])
    d.p('Por parcela, en la visita de línea base con marcación, se estima entre 2,5 y 3,5 horas para dos personas, sin contar el desplazamiento. En las visitas siguientes, sin marcación, se estima entre 1,5 y 2 horas. En total, el piloto toma unos tres días de campo y día y medio de oficina.')

    d.h1('PRODUCTOS Y APORTES')
    d.vinetas([
        '**Informe del piloto:** hallazgos, tiempos medidos y ajustes propuestos, en pocas páginas.',
        '**Ficha versión 5 y ajustes al instructivo.**',
        '**Decisión sobre la parcela y la numeración:** densidad medida, tamaño definitivo y regla para anclarla a dos núcleos.',
        '**Resultado de la calibración:** coincidencia entre guardabosques en vigor, fase, daños y altura.',
        '**Fotos de referencia** de las clases de vigor y de daño, tomadas en los propios predios.',
        '**Tiempo por parcela y por jornada,** para armar el calendario por sectores y estimar el costo de 16 o de 24 parcelas.',
        '**Primera idea de la variación entre parcelas.** Con cuatro parcelas no alcanza para fijar el número definitivo, que se calcula con la línea base, pero sirve para ver si los escenarios del instructivo son razonables.',
    ])

    d.h1('RIESGOS')
    d.tabla([3400, 5438], [
        ['Riesgo', 'Cómo se maneja'],
        ['Lluvia, neblina o tormenta eléctrica', 'Día de reserva y criterios de suspensión del instructivo (numeral 6).'],
        ['La densidad real es de 1.360 plantas por hectárea o más', 'Cada parcela de 25 × 50 m tendría de 170 a 200 plantas; con los tiempos medidos se decide con el jefe si se reduce la parcela antes de la línea base.'],
        ['La siembra no sigue el diseño', 'Es justamente lo que se busca saber: se documenta y se propone el ajuste de la parcela.'],
        ['Plantas pisadas durante la prueba', 'Normas de bajo impacto del instructivo; se registra cualquier daño causado.'],
        ['Acceso difícil a alguna parcela', 'Se anota la causa y el tiempo; si no se llega, se elige otra del mismo sector.'],
    ])

    d.h1('REFERENCIAS')
    for r in [
        'Aguas de Manizales S.A.S. E.S.P. BIC, Área de Recurso Hídrico. (s. f.). *Protocolo de monitoreo forestal: parcelas permanentes de seguimiento en zona de páramo* [Documento técnico de uso interno].',
        'Cohen, J. (1968). Weighted kappa: Nominal scale agreement with provision for scaled disagreement or partial credit. *Psychological Bulletin, 70*(4), 213–220. [https://doi.org/10.1037/h0026256](https://doi.org/10.1037/h0026256)',
        'Landis, J. R. y Koch, G. G. (1977). The measurement of observer agreement for categorical data. *Biometrics, 33*(1), 159–174. [https://doi.org/10.2307/2529310](https://doi.org/10.2307/2529310)',
    ]:
        d.referencia(r)


if __name__ == '__main__':
    construir(
        contenido,
        os.path.join(DOCUMENTOS, 'Propuesta_piloto_monitoreo_parcelas.docx'),
        titulo='PROPUESTA DE PRUEBA PILOTO',
        subtitulo='Monitoreo de parcelas permanentes en núcleos de restauración',
        encabezado='Propuesta de prueba piloto · Monitoreo de parcelas de restauración · Recurso Hídrico, Aguas de Manizales',
    )
