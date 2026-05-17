

from flask import Flask, jsonify, request
import psycopg2
import os

app = Flask(__name__)

def get_db():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        database=os.environ.get("DB_NAME", "studentsdb"),
        user=os.environ.get("DB_USER", "admin"),
        password=os.environ.get("DB_PASSWORD", "admin123")
    )

@app.route('/')
def home():
    return jsonify({
        "message": "🎓 API Gestion Etudiants - DevOps ISM",
        "version": "1.0",
        "endpoints": ["/etudiants", "/health"]
    })

@app.route('/health')
def health():
    return jsonify({"status": "ok"})

@app.route('/etudiants', methods=['GET'])
def get_etudiants():
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM etudiants;")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return jsonify(rows)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/etudiants', methods=['POST'])
def add_etudiant():
    data = request.get_json()
    try:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO etudiants (nom, prenom, email) VALUES (%s, %s, %s)",
            (data['nom'], data['prenom'], data['email'])
        )
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"message": "Etudiant ajouté !"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
