from flask import Flask, render_template, request, jsonify
from datetime import datetime
import uuid

from models import db, Todo
from config import Config
from wait_for_db import wait_for_db

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)


@app.route('/')
def index():
    todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return render_template('index.html', todos=[todo.to_dict() for todo in todos])

@app.route('/add-todo', methods=['POST'])
def add_todo():
    text = request.form.get('text', '').strip()
    if text:
        todo = Todo(text=text)
        db.session.add(todo)
        db.session.commit()
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return render_template('todo_list.html', todos=[todo.to_dict() for todo in todos])
    return '', 400

@app.route('/toggle-todo/<todo_id>', methods=['POST'])
def toggle_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    todo.completed = not todo.completed
    db.session.commit()
    return render_template('todo_item.html', todo=todo.to_dict())

@app.route('/delete-todo/<todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    todo = Todo.query.get_or_404(todo_id)
    db.session.delete(todo)
    db.session.commit()
    todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return render_template('todo_list.html', todos=[todo.to_dict() for todo in todos])

@app.route('/edit-todo/<todo_id>', methods=['POST'])
def edit_todo(todo_id):
    new_text = request.form.get('text', '').strip()
    if new_text:
        todo = Todo.query.get_or_404(todo_id)
        todo.text = new_text
        db.session.commit()
        return render_template('todo_item.html', todo=todo.to_dict())
    return '', 400

if __name__ == '__main__':
    wait_for_db()
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', debug=True)

