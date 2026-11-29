from flask import jsonify
from werkzeug.security import check_password_hash


def create_user(db, username, hashed_password, email):
    try:
        userId = db.execute('INSERT INTO users(email, username, password) VALUES(%s,%s,%s) RETURNING id', email, username, hashed_password)
        user = db.execute('SELECT * FROM users WHERE users.id = ?', userId)
        del user[0]['password']
        return jsonify({"status": True, "user":user[0]})
    except Exception as err:
        if 'duplicate key value' in str(err):
            if 'users_email_key' in str(err):
                return jsonify({"status": False, "message":"Email already exists"})
            if 'users_username_key' in str(err):
                return jsonify({"status": False, "message":"Username already exists"})
        print(err)
        return jsonify({"status":False, "message":"server error"})


def login_user(db, username, password):
    try:
        user = db.execute("SELECT * FROM users WHERE username = ?", username)
        if len(user) == 0:
            return jsonify({"status": False, "message": "Invalid username"})
        if not check_password_hash(user[0]['password'], password):
            return jsonify({"status": False, "message":"Invalid password"})
        print(user[0])
        del user[0]['password']
        return jsonify({"status":True, "user": user[0]})
    except Exception as err:
        return jsonify({"message":"server error"})