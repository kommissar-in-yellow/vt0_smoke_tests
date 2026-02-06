import json

todo_file = 'todo.json'

def add_item(item):
    with open(todo_file, 'a') as f:
        f.write(item + '\n')

def list_items():
    with open(todo_file, 'r') as f:
        return f.read().splitlines()

def mark_done(index):
    items = list_items()
    if 0 <= index < len(items):
        items[index] += ' (done)'
        with open(todo_file, 'w') as f:
            for item in items:
                f.write(item + '\n')

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print('Usage: python todo.py [add|list|done] [item]')
    else:
        command = sys.argv[1]
        if command == 'add' and len(sys.argv) > 2:
            add_item(sys.argv[2])
        elif command == 'list':
            print('\n'.join(list_items()))
        elif command == 'done' and len(sys.argv) > 2:
            mark_done(int(sys.argv[2]))
        else:
            print('Invalid command')
