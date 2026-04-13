from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/logs')
def logs():
    conn = sqlite3.connect('logs.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM logs")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
