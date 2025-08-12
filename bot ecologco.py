objetos = {
    'botella de plastico':{
        'reciclable': True,
        'tiempo_descomposicion':'450 años'
    },
    'bolsa de plastico':{
        'reciclable': True,
        'tiempo_descomposicion':'500 años'
    },
    'carton':{
        'reciclable': True,
        'tiempo_descomposicion':'1 año'
    },
    'cepillo de dientes':{
        'reciclable': True,
        'tiempo_descomposicion':'1 año',
        'manualidad': 'puedes usarlo para lmpiar el baño, las esquinas, la compu, etc... .'
    },
    'papel':{
        'reciclable': True,
        'tiempo_descomposicion':'1 año',
        'manualidad': 'papel reutilizable, para la imprenta, par las manualidades, etc... .'
    },
    'un vaso de papel con recubrimiento plastico':{
        'reciclable': False,
        'tiempo_descomposicion':'30 año',
    },
    'bolsa metalizada':{
        'reciclable': False,
        'tiempo_descomposicion':'100 año',
    },
}


def analizar_objetos(nombre_objeto):
    nombre_objeto = nombre_objeto.lower()
    if nombre_objeto not in objetos:
        return f'no reconozco este objeto\n intenta con estos--> {objetos.keys()}'
    datos = objetos[nombre_objeto]
    if datos ['reciclable'] == True:
        accion = 'RECICLAR'
    else:
        accion = 'NO PUEDE RECICLAR ESTE OBJETO'

    resultado =  "🔍 Objeto: " + nombre_objeto.title() + "\n"
    resultado += "♻️ Acción: " + accion + "\n"
    resultado += "⏳ Tiempo de descomposición: " + datos["tiempo_descomposicion"]

    return resultado
