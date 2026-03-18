FILEPATH ="todos_item.txt"

def get_todos(filepath=FILEPATH):
    """Read a text file and return list of to-do items """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local

def write_todos(todos_org, filepath=FILEPATH):
    """Write a list of to-do items to a text file """
    with open(filepath, 'w') as file:
        file.writelines(todos_org)

"""
 if __name__ == "__main__":
     print("Hello")
     print(get_todos())

"""