from storage import set_value, get_value

def handle_set(key, value):
    set_value(key, value)
    print("Stored successfully")

def handle_get(key):
    value = get_value(key)
    print("Value:", value)