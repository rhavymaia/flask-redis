import os
from flask import Flask, jsonify
import psycopg2
from redis import Redis

app = Flask(__name__)

# Extract connections from environment variables
DATABASE_URL = os.environ.get("DATABASE_URL")
REDIS_URL = os.environ.get("REDIS_URL")

redis_client = Redis.from_url(REDIS_URL)

def get_db_connection():
    return psycopg2.connect(DATABASE_URL)

@app.route("/")
def hello_world():
    # 1. Test Redis (increment a visitor counter)
    hits = redis_client.incr("hits")
    
    # 2. Test PostgreSQL (fetch database version)
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT version();")
    db_version = cur.fetchone()[0]
    cur.close()
    conn.close()
    
    return jsonify({
        "message": "Hello from Flask inside Docker!",
        "redis_counter": hits,
        "postgres_version": db_version
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
