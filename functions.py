FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """reads todos from a file"""
    with open(filepath, "r") as file1:
        todos1 = file1.readlines()
    return todos1

def write_todos(todos_arg, filepath=FILEPATH):
    """writes todos to a file"""
    with open(filepath, "w") as file:
        file.writelines(todos_arg)


if __name__ == "__main__":
    print("hello")
    print(get_todos())