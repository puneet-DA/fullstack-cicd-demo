import os
import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_status():
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "db"),
            database=os.getenv("DB_NAME", "appdb"),
            user=os.getenv("DB_USER", "appuser"),
            password=os.getenv("DB_PASS", "apppass"),
            connect_timeout=3
        )
        conn.close()
        return "connected"
    except Exception as e:
        return f"error: {str(e)}"

@app.route("/")
def home():
    return jsonify({
        "app": "DevOps Capstone App",
        "version": "1.0",
        "database": get_db_status()
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
