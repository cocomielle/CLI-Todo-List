todo = []
actions = ["Add", "Remove", "Show List", "Exit"]
running = True

def choose_action():
    choosing = True
    while choosing:
        prompt = input("Choose the number: ")
        
        if prompt == "1":
            add = input("What would you like to do?: ")
            todo.append(add)
        elif prompt == "2":
            try:
                remove = input("What would you like to remove?: ")
                if int(remove) >= 1:
                    todo.pop(int(remove) - 1)
                else:
                    print("Please pick a valid number!")
            except ValueError:
                print("Please enter a number!")
            except IndexError:
                print(f"Task #{remove} doesn't exist yet!")
        elif prompt == "3":
            if not todo:
                print("You have no tasks!")
            else:
                for index, task in enumerate(todo):
                    print(f"{index + 1}. {task}")
        elif prompt == "4":
            choosing = False
        else:
            print("Please enter a valid number!")

while running:
    print("Welcome to your To Do List!\n---------------\nWhat would you like to do today?")
    for index, action in enumerate(actions):
        print(f"{index + 1}. {action}")
    choose_action()
    break
print("Goodbye!")
