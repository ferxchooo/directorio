from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)

# 1. CONEXIÓN A MONGODB ATLAS
# Sustituye <TU_USUARIO>, <TU_PASSWORD> y <TU_CLUSTER> con tus credenciales reales
MONGO_URI = "mongodb+srv://user_directorio:YUjM74NdkJkvrWtP@cluster0.5x95bfb.mongodb.net/?retryWrites=true&w=majority"
client = MongoClient(MONGO_URI)

# Seleccionamos la base de datos y la colección
db = client['gestion_turismo']
coleccion_participantes = db['participantes']

# 2. RUTA PRINCIPAL (Carga la interfaz HTML)
@app.route('/')
def index():
    return render_template('index.html')

# 3. ENDPOINT: OBTENER TODOS LOS REGISTROS (GET)
@app.route('/api/participantes', methods=['GET'])
def get_participantes():
    try:
        # Buscamos todos los documentos en la colección
        participantes = list(coleccion_participantes.find({}))
        
        # Mapeo crucial: Convertimos el _id de Mongo a un string normal para evitar errores de JSON
        for p in participantes:
            p['_id'] = str(p['_id'])
            
        return jsonify(participantes), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# 4. ENDPOINT: GUARDAR UN NUEVO REGISTRO (POST)
@app.route('/api/participantes', methods=['POST'])
def add_participante():
    try:
        # Recibimos el JSON desde el frontend
        nuevo_dato = request.json
        
        # Insertamos en la base de datos
        resultado = coleccion_participantes.insert_one(nuevo_dato)
        
        # Devolvemos éxito y el ID generado
        return jsonify({"mensaje": "Participante agregado", "id": str(resultado.inserted_id)}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# 5. ENDPOINT: ELIMINAR UN REGISTRO (DELETE)
@app.route('/api/participantes/<id>', methods=['DELETE'])
def delete_participante(id):
    try:
        # Borramos usando el ObjectId que nos manda el frontend
        resultado = coleccion_participantes.delete_one({"_id": ObjectId(id)})
        
        if resultado.deleted_count == 1:
            return jsonify({"mensaje": "Participante eliminado exitosamente"}), 200
        else:
            return jsonify({"error": "Participante no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ARRANQUE DEL SERVIDOR
if __name__ == '__main__':
    # Usamos 0.0.0.0 para prepararlo para despliegue en la nube
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
