#!/usr/bin/env python3
"""Ficha técnica de la siembra (borrador v1, propuesta para el instructivo general).

Uso: python3 generadores/ficha_tecnica_siembra.py
Escribe documentos/borradores/Ficha_tecnica_siembra_v1.docx. No modifica los documentos oficiales.
"""
import os

from formato import DOCUMENTOS, construir

SALIDA = os.path.join(DOCUMENTOS, 'borradores')

# Columnas del formulario: Campo / Valor / Fuente / Verificado en campo
ANCHOS = [2900, 2700, 1900, 1338]
CAB = ['Campo', 'Valor', 'Fuente', 'Verificado en campo']


def bloque(d, filas):
    d.tabla(ANCHOS, [CAB] + [[c, '', f, 'Sí / No / No aplica'] for c, f in filas])


def contenido(d):
    d.titulo()

    d.nota('Importante:', 'este documento es una propuesta en borrador para el instructivo general de monitoreo. No reemplaza ni modifica los documentos oficiales del caso Barcelona y Playa Larga.')

    d.h1('OBJETIVO')
    d.p('Reunir en un solo formato los datos de cada siembra o intervención de restauración que el monitoreo necesita para definir la unidad de muestreo, calcular los indicadores y responder por la inversión. Con esta ficha, el instructivo general describe un método único y cada siembra aporta sus propios parámetros (densidad, diseño, especies y fechas), en lugar de fijarlos en el texto del instructivo.')

    d.h1('ALCANCE')
    d.p('Aplica a toda siembra o intervención en predios administrados por Aguas de Manizales que vaya a entrar al monitoreo, sea pasada, en curso o futura: nucleación, siembra en líneas, enriquecimiento, encerramiento sin siembra u otra. Se llena una ficha por siembra; si un predio tuvo siembras en años distintos, cada una lleva su ficha.')

    d.h1('RESPONSABLES')
    d.vinetas([
        '**Profesional encargado del monitoreo:** llena la ficha en oficina con los documentos del ejecutor, la completa en campo durante la instalación de las parcelas y la mantiene al día.',
        '**Líder del área:** revisa la ficha antes de la línea base, porque de ella salen el tamaño de la parcela, el número de parcelas y los indicadores que se van a reportar.',
    ])

    d.h1('CÓMO SE LLENA')
    d.pasos([
        'Pedir dentro de la empresa los documentos que entregó el ejecutor: contrato, diseño aprobado, informes de siembra y de mantenimiento, polígonos y listados de especies.',
        'Llenar la columna **Valor** con lo que digan los documentos y anotar en **Fuente** el documento y la página. Lo que no aparezca se escribe «sin información»; nunca se deja la casilla en blanco ni se completa con un supuesto.',
        'Durante la instalación de las parcelas, verificar en campo los datos de diseño (plantas por unidad, distancias, diámetros) y marcar la columna **Verificado en campo**. Si lo observado difiere del documento, se anota lo observado en el numeral 12 (Verificación en campo) y se usa ese valor para el monitoreo.',
        'Actualizar la ficha cuando haya resiembras, mantenimientos o cambios en el área intervenida.',
    ])
    d.nota('Criterio técnico:', 'la supervivencia solo puede calcularse contra un número de plantas sembradas conocido y verificable. Por eso la ficha separa lo que dice el documento del ejecutor de lo que se comprobó en campo, y registra las resiembras: si una planta muerta se reemplazó y no se sabe, la nueva cuenta como sobreviviente y la supervivencia aparece más alta de lo que fue.')

    d.h1('IDENTIFICACIÓN')
    bloque(d, [
        ('Código de la siembra (predio + año, p. ej. BR-2024)', 'Lo asigna el profesional'),
        ('Predio y código de dos letras', 'Tabla de predios'),
        ('Propietario del predio (Aguas, Infi, Alcaldía u otro)', 'Tabla de predios'),
        ('Microcuenca o fuente hídrica que protege', 'Tabla de predios / SIG'),
        ('Ejecutor y número de contrato o convenio', 'Contrato'),
        ('Fecha de inicio y de fin de la siembra', 'Informe de siembra'),
        ('Periodo de mantenimiento a cargo del ejecutor, si el contrato lo incluyó', 'Contrato'),
        ('Inversión total (COP) y qué incluye', 'Contrato / informe financiero'),
    ])

    d.h1('OBJETIVO DE LA INTERVENCIÓN')
    bloque(d, [
        ('Tipo de intervención: restauración ecológica, rehabilitación o recuperación', 'Diseño aprobado'),
        ('Función principal (ronda hídrica, faja protectora, control de erosión, conectividad u otra)', 'Diseño aprobado'),
        ('Ecosistema de referencia (páramo, bosque altoandino u otro) y sitio de referencia propuesto', 'Diseño aprobado / profesional'),
        ('Metas que fijó el diseño o el contrato (p. ej., supervivencia mínima garantizada)', 'Contrato'),
    ])
    d.p('El tipo de intervención se clasifica con las definiciones del Plan Nacional de Restauración (MADS, 2015): la restauración ecológica busca iniciar o acelerar el restablecimiento de un área degradada; la rehabilitación, recuperar la productividad o los servicios del ecosistema; y la recuperación, devolverle utilidad al ecosistema. La clase define qué indicadores de efecto ecológico se reportan (ver la matriz de indicadores propuesta).')

    d.h1('DISEÑO DE LA SIEMBRA')
    bloque(d, [
        ('Estrategia (nucleación, líneas, enriquecimiento, encerramiento sin siembra u otra)', 'Diseño aprobado'),
        ('Unidad de siembra (núcleo, línea, parche) y plantas por unidad', 'Diseño aprobado'),
        ('Distancia entre plantas dentro de la unidad (m)', 'Diseño aprobado'),
        ('Diámetro o longitud de la unidad (m)', 'Diseño aprobado'),
        ('Distancia entre unidades (m)', 'Diseño aprobado'),
        ('Unidades por hectárea y plantas por hectárea', 'Diseño aprobado'),
        ('Plantas de control: sembradas fuera de las unidades para comparar su desempeño con las de dentro. Número y ubicación, si las hay', 'Diseño aprobado'),
    ])

    d.h1('ESPECIES SEMBRADAS')
    d.p('Una fila por especie. La posición se anota solo si el diseño asigna lugares fijos dentro de la unidad de siembra (por ejemplo, centro, borde o franja de una unidad).', sig=True)
    d.tabla([2400, 1300, 1200, 1500, 1400, 1038], [
        ['Especie (nombre científico y común)', 'Posición en la unidad', 'Cantidad sembrada', 'Origen del material (vivero, rescate o región)', 'Altura al sembrar (cm)', 'Fuente'],
        ['', '', '', '', '', ''],
        ['', '', '', '', '', ''],
        ['', '', '', '', '', ''],
        ['', '', '', '', '', ''],
        ['', '', '', '', '', ''],
        ['Total', '', '', '', '', ''],
    ])

    d.h1('MANEJO Y MANTENIMIENTO')
    bloque(d, [
        ('Preparación del sitio (plateo, ahoyado, retiro de pasto u otra)', 'Informe de siembra'),
        ('Fertilización o enmiendas (producto, dosis, fecha)', 'Informe de siembra'),
        ('Encerramiento o aislamiento del ganado (fecha y estado)', 'Informe / visita'),
        ('Control de herbáceas que compiten (pajonal, pantanera, falsa poa): método y frecuencia, por ejemplo guadaña cada 3 o 4 meses', 'Informes / guardabosques'),
        ('Mantenimientos realizados (fechas, labores y quién los hizo: ejecutor, guardabosques u otro)', 'Informes del ejecutor o registros del área'),
    ])
    d.p('Resiembras: una fila por evento, las haga el ejecutor o el área. Es el dato que más afecta el cálculo de la supervivencia.', sig=True)
    d.tabla([1800, 2600, 1700, 2738], [
        ['Fecha', 'Especies', 'Cantidad', 'Fuente'],
        ['', '', '', ''],
        ['', '', '', ''],
        ['', '', '', ''],
    ])
    bloque(d, [
        ('Supervivencia o prendimiento que reportó el ejecutor (%), fecha y método. Solo si el contrato incluyó mantenimiento o una entrega con conteo de plantas; si el ejecutor solo sembró, se marca «No aplica»', 'Informe de entrega o de mantenimiento'),
    ])

    d.h1('ÁREA')
    bloque(d, [
        ('Área total del predio (ha)', 'Tabla de predios'),
        ('Área intervenida o sembrada (ha)', 'Polígono'),
        ('Polígono del área sembrada: formato, origen (ejecutor, ortomosaico de dron o digitalización propia) y fecha', 'Profesional'),
        ('Rango de altitud (m s. n. m.)', 'Modelo de elevación'),
        ('Pendiente media y máxima (°)', 'Modelo de elevación / campo'),
        ('Zonas excluidas del muestreo (bosque, drenajes, vías) y motivo', 'Diseño de muestreo'),
    ])

    d.h1('MONITOREO')
    d.p('Esta sección la define el profesional con el instructivo general, a partir de las secciones anteriores.', sig=True)
    bloque(d, [
        ('Estrato al que pertenece la siembra', 'Diseño de muestreo'),
        ('Unidad de muestreo: forma y tamaño de la parcela y unidades de siembra completas que contiene', 'Instructivo general'),
        ('Intensidad de muestreo (%) y número de parcelas', 'Diseño de muestreo'),
        ('Parcelas testigo y de referencia asociadas', 'Diseño de muestreo'),
        ('Fecha de la línea base y meses de evaluación', 'Calendario'),
        ('Tipo de línea base: al sembrar o tardía', 'Ver nota'),
    ])
    d.nota('Criterio técnico:', 'si la siembra no se midió al sembrar, la línea base es tardía. En ese caso, cuando el diseño se puede verificar en campo (platos o sitios de siembra visibles y contables), la supervivencia se estima contra los sitios contados; si no se puede verificar, se reporta la densidad de plantas vivas por hectárea y la supervivencia se calcula desde la primera medición. Esta regla es una propuesta y queda sujeta a aprobación.')

    d.h1('VERIFICACIÓN EN CAMPO')
    d.p('Se llena durante la instalación de las parcelas o en el piloto. Si la diferencia entre lo documentado y lo observado es grande, el monitoreo usa lo observado y la ficha lo deja registrado.', sig=True)
    d.tabla([2900, 1900, 1900, 2138], [
        ['Dato', 'Según el documento', 'Observado en campo', 'Observación'],
        ['Plantas por unidad de siembra', '', '', ''],
        ['Distancia entre plantas (m)', '', '', ''],
        ['Diámetro o longitud de la unidad (m)', '', '', ''],
        ['Distancia entre unidades (m)', '', '', ''],
        ['Unidades completas por parcela', '', '', ''],
        ['Plantas por hectárea (comparar diseño, presupuesto y campo)', '', '', ''],
        ['Especies presentes que no figuran en el listado', '', '', ''],
    ])

    d.p('**Diligenció:** ____________________   **Fecha:** ____________   **Revisó:** ____________________', antes=240)

    d.h1('REFERENCIAS')
    for r in [
        'Ministerio de Ambiente y Desarrollo Sostenible [MADS]. (2015). *Plan Nacional de Restauración: restauración ecológica, rehabilitación y recuperación de áreas disturbadas*. MADS. [https://www.minambiente.gov.co/wp-content/uploads/2025/12/Plan-Nacional-de-Restauracion-2-3.pdf](https://www.minambiente.gov.co/wp-content/uploads/2025/12/Plan-Nacional-de-Restauracion-2-3.pdf)',
    ]:
        d.referencia(r)


if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    construir(contenido, os.path.join(SALIDA, 'Ficha_tecnica_siembra_v1.docx'),
              titulo='FICHA TÉCNICA DE LA SIEMBRA',
              subtitulo='Formato para el monitoreo de áreas de restauración · Borrador v1',
              encabezado='Ficha técnica de la siembra · Borrador v1 · Recurso Hídrico, Aguas de Manizales')
