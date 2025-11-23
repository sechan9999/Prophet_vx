"""
웹 기반 TODO 앱 - Flask 버전
localhost:3000에서 실행됩니다
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)
TODO_FILE = "todos.json"


def load_todos():
    """파일에서 TODO 목록을 불러옵니다"""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_todos(todos):
    """TODO 목록을 파일에 저장합니다"""
    with open(TODO_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


@app.route('/')
def index():
    """메인 페이지를 보여줍니다"""
    todos = load_todos()
    return render_template('index.html', todos=todos)


@app.route('/add', methods=['POST'])
def add_todo():
    """새로운 TODO를 추가합니다"""
    task = request.form.get('task', '').strip()
    
    if task:
        todos = load_todos()
        new_todo = {
            'id': len(todos) + 1,
            'task': task,
            'completed': False,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        todos.append(new_todo)
        save_todos(todos)
    
    return redirect(url_for('index'))


@app.route('/complete/<int:todo_id>')
def complete_todo(todo_id):
    """TODO를 완료 처리합니다"""
    todos = load_todos()
    
    for todo in todos:
        if todo['id'] == todo_id:
            todo['completed'] = not todo['completed']  # 토글
            save_todos(todos)
            break
    
    return redirect(url_for('index'))


@app.route('/delete/<int:todo_id>')
def delete_todo(todo_id):
    """TODO를 삭제합니다"""
    todos = load_todos()
    
    # ID로 찾아서 삭제
    todos = [todo for todo in todos if todo['id'] != todo_id]
    
    # ID 재정렬
    for i, todo in enumerate(todos):
        todo['id'] = i + 1
    
    save_todos(todos)
    return redirect(url_for('index'))


@app.route('/api/todos')
def get_todos():
    """API: 모든 TODO를 JSON으로 반환"""
    todos = load_todos()
    return jsonify(todos)


if __name__ == '__main__':
    # templates 폴더가 없으면 생성
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    print("🚀 TODO 앱이 시작됩니다!")
    print("🌐 브라우저에서 http://localhost:3000 을 열어주세요")
    print("⏹️  종료하려면 Ctrl+C를 누르세요")
    
    app.run(debug=True, host='0.0.0.0', port=3000)
