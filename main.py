from node import handle_set, handle_get
from client import get_command
from storage import show_all

while True:

    print("\nCommands:")
    print("SET  - store key and value")
    print("GET  - retrieve value")
    print("SHOW - show all data")
    print("EXIT - quit")

    cmd = get_command()

    if cmd == "SET":
        key = input("Enter key: ")
        value = input("Enter value: ")
        handle_set(key, value)

    elif cmd == "GET":
        key = input("Enter key: ")
        handle_get(key)

    elif cmd == "SHOW":
        print("Stored Data:", show_all())

    elif cmd == "EXIT":
        print("Exiting system...")
        break

    else:
        print("Invalid command")