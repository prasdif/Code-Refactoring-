from flask import Flask, request, jsonify, g
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
DATABASE = 'users.db'


def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row  # dict-like rows
    return g.db

@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop('db', None)
    if db:
        db.close()


@app.route('/')
def home():
    return jsonify(message="User Management System"), 200

@app.route('/users', methods=['GET'])
def get_all_users():
    db = get_db()
    users = db.execute("SELECT id, name, email FROM users").fetchall()
    return jsonify([dict(user) for user in users]), 200

@app.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    db = get_db()
    user = db.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,)).fetchone()
    if user:
        return jsonify(dict(user)), 200
    return jsonify(error="User not found"), 404

@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or not all(k in data for k in ('name', 'email', 'password')):
        return jsonify(error="Missing required fields"), 400

    hashed_password = generate_password_hash(data['password'])
    db = get_db()
    db.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
               (data['name'], data['email'], hashed_password))
    db.commit()
    return jsonify(message="User created successfully"), 201

@app.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    if not data or not all(k in data for k in ('name', 'email')):
        return jsonify(error="Invalid data"), 400

    db = get_db()
    db.execute("UPDATE users SET name = ?, email = ? WHERE id = ?",
               (data['name'], data['email'], user_id))
    db.commit()
    return jsonify(message="User updated"), 200

@app.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    db = get_db()
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()
    return jsonify(message=f"User {user_id} deleted"), 200

@app.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return jsonify(error="Please provide a name to search"), 400

    db = get_db()
    users = db.execute("SELECT id, name, email FROM users WHERE name LIKE ?", (f"%{name}%",)).fetchall()
    return jsonify([dict(user) for user in users]), 200

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not all(k in data for k in ('email', 'password')):
        return jsonify(error="Missing login credentials"), 400

    db = get_db()
    user = db.execute("SELECT id, password FROM users WHERE email = ?", (data['email'],)).fetchone()
    if user and check_password_hash(user['password'], data['password']):
        return jsonify(status="success", user_id=user['id']), 200
    return jsonify(status="failed", error="Invalid credentials"), 401


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5009, debug=True)
