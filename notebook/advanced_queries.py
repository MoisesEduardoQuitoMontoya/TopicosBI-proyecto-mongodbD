# notebook/advanced_queries.py
from connect import db
libros = db.libros

# $and implícito
for doc in libros.find({'autor': 'Cervantes', 'anio': {'$lte': 1615}}):
    print(doc)

# $or
for doc in libros.find({'$or': [{'autor': 'Cervantes'}, {'anio': {'$gte': 1900}}]}):
    print(doc)

# $not
for doc in libros.find({'anio': {'$not': {'$gte': 2000}}}):
    print(doc)

# $nor
for doc in libros.find({'$nor': [{'anio': {'$lt': 1500}}, {'stock': 0}] } ):
    print(doc)

# Arrays: $all, $size, $elemMatch

# Documentos ejemplo:
# {titulo: 'X', categorias: ['novela','historia'], reseñas: [{'usuario':'a', 'puntos':5}, ...]}

# $all — contiene todas las categorías dadas
libros.find({'categorias': {'$all': ['novela', 'historia']}})

# $size — arrays con longitud exacta
libros.find({'categorias': {'$size': 2}})

# $elemMatch — filtro complejo en elementos del array
libros.find({'reseñas': {'$elemMatch': {'usuario': 'juan', 'puntos': {'$gte': 4}}}})

# Documentos embebidos
# Buscar por autor dentro de un subdocumento 'editor': {nombre: 'XYZ', direccion: {...}}
libros.find({'editor.nombre': 'Santillana'})

# Expresiones regulares (búsqueda por título que empiece con La)
libros.find({'titulo': {'$regex': '^La', '$options': 'i'}})

#Ordenamiento, límites, saltos y contar
# Ordenar por año descendente, limitar 5, saltar 2
for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])

# Contar documentos
count = libros.count_documents({'anio': {'$gte': 1900}})
print('Cantidad:', count)

