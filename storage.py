store = {}

def set_value(key, value):
    store[key] = value

def get_value(key):
    if key in store:
        return store[key]
    else:
        return "Key not found"

def show_all():
    return store