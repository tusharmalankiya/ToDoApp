import os
# from dotenv import load_dotenv
# load_dotenv()

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
# from cs50 import SQL
from werkzeug.security import check_password_hash, generate_password_hash

from database.connection import db, build_schema
import database.queries as queries

# Build Schema
build_schema()

# app = Flask(__name__)

app = Flask(
    __name__,
    static_folder="../client/build/assets",
    static_url_path="/assets"
)
CORS(app)

FRONTEND_FOLDER = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../client/build"
    )
)


# @app.route("/", methods=["GET"])
# def index():
#     return jsonify({'message':'This is index'})
 

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    if data['password'] != data['confirmPassword']:
        return jsonify({"status": False, message: "passwords doesn't match"})
    
    hashed_password = generate_password_hash(data['password'])
    return queries.create_user(data['username'], hashed_password, data['email'])


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    return queries.login_user(data["username"], data["password"])

# add and get categories
@app.route("/categories", methods=["GET", "POST", "PATCH"])
def categories():
    # get all categories
    if request.method == "GET":
        userId = request.args.get("userId")
        try:
            return queries.get_categories(userId)
        except Exception as err:
            print(err)
            return jsonify({"status":False, "message":"server error"})

    # add category if not exists
    if request.method == "POST":
        data = request.get_json()
        # print(data)
        try:
            return queries.add_category(data['userId'], data['title'])
        except Exception as err:
            print(err)
            return jsonify({"status":False, "message":"server error"})

    # update category
    if request.method == "PATCH":
        data = request.get_json()
        print("patch data",data)
        try:
            return queries.update_category(data['title'], data['userId'], data['categoryId'])
        except Exception as err:
            print(err)
            return jsonify({"status":False, "message":"server error"})

# delete category
@app.route("/categories/<int:categoryId>", methods=["DELETE"])
def delete_category(categoryId):
    print(categoryId)
    try:
        return queries.delete_category(categoryId)
    except Exception as err:
        print(err)
        return jsonify({"status":False, "message":"server error"})

@app.route("/tasks", methods=["GET", "POST", "PATCH"])
def tasks():
    if request.method == "GET":
        try:
            return queries.get_tasks(request.args.get('userId'), request.args.get('categoryId'))
        except Exception as err:
            print(err)
            return jsonify({"status":False, "message":"server error"})
        
    if request.method == "POST":
        data = request.get_json()
        print(data)
        try:
            return queries.add_task(data['name'], data['categoryId'], data['userId'])
        except Exception as err:
            print(err)
            return jsonify({"status":False, "message":"server error"})
        
    if request.method == "PATCH":
        data = request.get_json()
        print(data)
        if data['action'] == "NAME_CHANGE":        
            try:
                return queries.update_task_name(data['name'], data['categoryId'], data['userId'], data['taskId'])
            except Exception as err:
                print(err)
                return jsonify({"status":False, "message":"server error"})

        if data['action'] == "STATUS_CHANGE":
            try:
                return queries.update_task_status(data['completed'], data['taskId'])
            except Exception as err:
                print(err)
                return jsonify({"status":False, "message":"server error"})

# delete task
@app.route("/tasks/<int:taskId>", methods=["DELETE"])
def delete_task(taskId):
    try:
        return queries.delete_task(taskId)
    except Exception as err:
        print(err)
        return jsonify({"status":False, "message":"server error"})




@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def serve_react(path):
    file_path = os.path.join(FRONTEND_FOLDER, path)

    if path and os.path.isfile(file_path):
        return send_from_directory(FRONTEND_FOLDER, path)

    return send_from_directory(FRONTEND_FOLDER, "index.html")

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)