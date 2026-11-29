from database.connection import db, DATABASE_TYPE

if DATABASE_TYPE == "sqlite":
    from database.sql.sqlite import users, categories, tasks

elif DATABASE_TYPE == "postgresql":
    # from database.sql import postgresql as queries
    from database.sql.postgresql import users, categories, tasks

else:
    raise ValueError("Unsupported database")



def create_user(username, hashed_password, email):
    return users.create_user(db, username, hashed_password, email)

def login_user(username, password):
    return users.login_user(db, username, password)

def get_categories(userId):
    return categories.get_categories(db, userId)

def add_category(userId, title):
    return categories.add_category(db, userId, title)

def update_category(title, userId, categoryId):
    return categories.update_category(db, title, userId, categoryId)

def delete_category(categoryId):
    return categories.delete_category(db, categoryId)

def get_tasks(userId, categoryId):
    return tasks.get_tasks(db, userId, categoryId)

def add_task(name, categoryId, userId):
    return tasks.add_task(db, name, categoryId, userId)

def update_task_name(name, categoryId, userId, taskId):
    return tasks.update_task_name(db, name, categoryId, userId, taskId)

def update_task_status(completed, taskId):
    return tasks.update_task_status(db, completed, taskId)
    
def delete_task(taskId):
    return tasks.delete_task(db, taskId)
