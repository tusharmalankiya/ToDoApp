from flask import jsonify

def get_categories(db, userId):
    categories = db.execute('SELECT * FROM categories WHERE "userId" = ?', userId)
    return jsonify({"status":True, "categories":categories, "message":"categories fetched"})


def add_category(db, userId, title):
    isCategory = db.execute('SELECT * FROM categories WHERE title = ? AND "userId" = ?', title, userId)
    
    if len(isCategory) > 0:
        return jsonify({"status":False, "message":"Category already exists"})
    
    categoryId = db.execute('INSERT INTO categories("userId", title) VALUES(?,?)', userId, title)
    print('this category', categoryId)
    return jsonify({"status":True, "message":"Category created", "categoryId": categoryId})


def update_category(db, title, userId, categoryId):
    isCategory = db.execute('SELECT * FROM categories WHERE title = ? AND "userId" = ? AND categories.id != ?', title, userId, categoryId)
    if len(isCategory) > 0:
        return jsonify({"status":False, "message":"Category already exists"})
    db.execute("UPDATE categories SET title = ? WHERE id = ?", title, categoryId)
    return jsonify({"status":True, "message":"Category updated"})


def delete_category(db, categoryId):
    db.execute('DELETE FROM tasks WHERE "categoryId" = ?', categoryId)
    db.execute("DELETE FROM categories WHERE categories.id = ?", categoryId)
    return jsonify({"status":True, "message":"Category deleted"})