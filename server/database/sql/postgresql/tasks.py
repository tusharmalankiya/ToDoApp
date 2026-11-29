from flask import jsonify

def get_tasks(db, userId, categoryId):
    tasks = db.execute('SELECT * FROM tasks WHERE "userId" = ? AND "categoryId" = ?', userId, categoryId)
    return jsonify({"status":True, "tasks":tasks, "message":"Tasks fetched"})

# from sqlalchemy import create_engine, text
# import os
# engine = create_engine(os.environ["DATABASE_URL"])

# def add_task(db, name, categoryId, userId):

#     isTask = db.execute(
#         'SELECT * FROM tasks WHERE name = ? AND "categoryId" = ? AND "userId" = ?',
#         name, categoryId, userId
#     )

#     if len(isTask) > 0:
#         return jsonify({"status": False, "message": "Task already exists"})

#     with engine.begin() as conn:
#         result = conn.execute(
#             text("""
#                 INSERT INTO tasks ("categoryId", "userId", name)
#                 VALUES (:categoryId, :userId, :name)
#                 RETURNING id
#             """),
#             {
#                 "categoryId": categoryId,
#                 "userId": userId,
#                 "name": name
#             }
#         )

#         taskId = result.scalar_one()

#     return jsonify({
#         "status": True,
#         "taskId": taskId,
#         "message": "Task created"
#     })
def add_task(db, name, categoryId, userId):
    isTask = db.execute('SELECT * FROM tasks WHERE name = %s AND "categoryId" = %s AND "userId" = %s', name, categoryId, userId)
    if len(isTask) > 0:
        return jsonify({"status": False, "message":"Task already exists"})
    taskId = db.execute('INSERT INTO tasks("categoryId", "userId", name) VALUES(%s,%s,%s) RETURNING id', categoryId, userId, name)
    print(taskId)
    return jsonify({"status":True, "taskId":taskId, "message":"Task created"})

def update_task_name(db, name, categoryId, userId, taskId):
    isTask = db.execute('SELECT * FROM tasks WHERE name = ? AND "categoryId" = ? AND "userId" = ? AND tasks.id != ?', name, categoryId, userId, taskId)
    if len(isTask) > 0:
        return jsonify({"status": False, "message":"Task already exists"})
    taskId = db.execute("UPDATE tasks SET name = ? WHERE tasks.id = ?", name, taskId)
    return jsonify({"status":True, "message":"Task updated"})
   

def update_task_status(db, completed, taskId):
    taskId = db.execute("UPDATE tasks SET completed = ? WHERE tasks.id = ?", completed, taskId)
    return jsonify({"status":True, "message":"Task updated"})
   
def delete_task(db, taskId):
    db.execute("DELETE FROM tasks WHERE tasks.id = ?", taskId)
    return jsonify({"status":True, "message":"Task deleted"})