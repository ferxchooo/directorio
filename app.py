from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)

# Conexión directa a tu base de datos en MongoDB Atlas
MONGO_URI = "mongodb+srv://user_directorio:YUjM74NdkJkvrWtP@cluster0.5x95bfb.mongodb.net/?retryWrites=true&w=majority&tls=true&tlsAllowInvalidCertificates=true"
client = MongoClient(MONGO_URI)

db = client['gestion_turismo']
coleccion_participantes = db['participantes']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/participantes', methods=['GET'])
def get_participantes():
    try:
        participantes = list(coleccion_participantes.find({}))
        for p in participantes:
            p['_id'] = str(p['_id'])
        return jsonify(participantes), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/participantes', methods=['POST'])
def add_participante():
    try:
        nuevo_dato = request.json
        resultado = coleccion_participantes.insert_one(nuevo_dato)
        return jsonify({"mensaje": "Participante agregado", "id": str(resultado.inserted_id)}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/participantes/<id>', methods=['DELETE'])
def delete_participante(id):
    try:
        resultado = coleccion_participantes.delete_one({"_id": ObjectId(id)})
        if resultado.deleted_count == 1:
            return jsonify({"mensaje": "Participante eliminado exitosamente"}), 200
        else:
            return jsonify({"error": "Participante no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)

# Conexión directa a tu base de datos en MongoDB Atlas
MONGO_URI = "mongodb+srv://user_directorio:YUjM74NdkJkvrWtP@cluster0.5x95bfb.mongodb.net/?retryWrites=true&w=majority&tls=true&tlsAllowInvalidCertificates=true"
client = MongoClient(MONGO_URI)

db = client['gestion_turismo']
coleccion_participantes = db['participantes']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/participantes', methods=['GET'])
def get_participantes():
    try:
        participantes = list(coleccion_participantes.find({}))
        for p in participantes:
            p['_id'] = str(p['_id'])
        return jsonify(participantes), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/participantes', methods=['POST'])
def add_participante():
    try:
        nuevo_dato = request.json
        resultado = coleccion_participantes.insert_one(nuevo_dato)
        return jsonify({"mensaje": "Participante agregado", "id": str(resultado.inserted_id)}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/participantes/<id>', methods=['DELETE'])
def delete_participante(id):
    try:
        resultado = coleccion_participantes.delete_one({"_id": ObjectId(id)})
        if resultado.deleted_count == 1:
            return jsonify({"mensaje": "Participante eliminado exitosamente"}), 200
        else:
            return jsonify({"error": "Participante no encontrado"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
