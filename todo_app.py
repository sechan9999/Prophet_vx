"""
간단한 TODO 앱
기능: 할 일 추가, 목록 보기, 완료 표시, 삭제
"""
"""
간단한 TODO 앱
기능: 할 일 추가, 목록 보기, 완료 표시, 삭제
"""

import json
import os
from datetime import datetime

# TODO 데이터를 저장할 파일명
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


def add_todo(todos):
    """새로운 할 일을 추가합니다"""
    task = input("할 일을 입력하세요: ").strip()
    if task:
        todo = {
            'id': len(todos) + 1,
            'task': task,
            'completed': False,
            'created_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        todos.append(todo)
        save_todos(todos)
        print(f"✅ '{task}' 추가됨!")
    else:
        print("❌ 할 일을 입력해주세요.")


def view_todos(todos):
    """모든 할 일을 보여줍니다"""
    if not todos:
        print("\n📭 할 일이 없습니다!")
        return
    
    print("\n" + "="*60)
    print("📝 TODO 목록")
    print("="*60)
    
    for todo in todos:
        status = "✓" if todo['completed'] else "○"
        task = todo['task']
        task_id = todo['id']
        created = todo['created_at']
        
        # 완료된 항목은 취소선 효과
        if todo['completed']:
            print(f"[{task_id}] {status} {task} (완료됨 - {created})")
        else:
            print(f"[{task_id}] {status} {task} ({created})")
    
    print("="*60 + "\n")


def complete_todo(todos):
    """할 일을 완료 처리합니다"""
    view_todos(todos)
    
    if not todos:
        return
    
    try:
        todo_id = int(input("완료할 할 일의 번호를 입력하세요: "))
        
        # ID로 TODO 찾기
        for todo in todos:
            if todo['id'] == todo_id:
                if todo['completed']:
                    print("⚠️  이미 완료된 할 일입니다.")
                else:
                    todo['completed'] = True
                    save_todos(todos)
                    print(f"✅ '{todo['task']}' 완료!")
                return
        
        print("❌ 해당 번호의 할 일을 찾을 수 없습니다.")
    
    except ValueError:
        print("❌ 올바른 번호를 입력해주세요.")


def delete_todo(todos):
    """할 일을 삭제합니다"""
    view_todos(todos)
    
    if not todos:
        return
    
    try:
        todo_id = int(input("삭제할 할 일의 번호를 입력하세요: "))
        
        # ID로 TODO 찾아서 삭제
        for i, todo in enumerate(todos):
            if todo['id'] == todo_id:
                deleted_task = todo['task']
                todos.pop(i)
                
                # ID 재정렬
                for j, t in enumerate(todos):
                    t['id'] = j + 1
                
                save_todos(todos)
                print(f"🗑️  '{deleted_task}' 삭제됨!")
                return
        
        print("❌ 해당 번호의 할 일을 찾을 수 없습니다.")
    
    except ValueError:
        print("❌ 올바른 번호를 입력해주세요.")


def show_menu():
    """메뉴를 표시합니다"""
    print("\n" + "="*40)
    print("📌 TODO 앱 메뉴")
    print("="*40)
    print("1. 할 일 추가")
    print("2. 목록 보기")
    print("3. 완료 표시")
    print("4. 삭제")
    print("5. 종료")
    print("="*40)


def main():
    """메인 함수 - 프로그램의 시작점"""
    print("\n🎯 TODO 앱에 오신 것을 환영합니다!")
    
    todos = load_todos()
    
    while True:
        show_menu()
        choice = input("\n선택하세요 (1-5): ").strip()
        
        if choice == '1':
            add_todo(todos)
        elif choice == '2':
            view_todos(todos)
        elif choice == '3':
            complete_todo(todos)
        elif choice == '4':
            delete_todo(todos)
        elif choice == '5':
            print("\n👋 TODO 앱을 종료합니다. 좋은 하루 되세요!")
            break
        else:
            print("❌ 1-5 사이의 숫자를 입력해주세요.")


# 프로그램 실행
if __name__ == "__main__":
    main()
