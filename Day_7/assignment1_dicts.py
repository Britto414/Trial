CONFIG = {
    "host": "localhost",
    "port": 5000,
    "debug": False,
    "max_connections": 100,
    "db_name": "trainee_db",
}


def get_config(key, default=None):
    return CONFIG.get(key, default)


def update_config(updates):
    for key, new_value in updates.items():
        print(f"{key}: {CONFIG.get(key)} --> {new_value}")
    CONFIG.update(updates)


def reset_config(key):
    existed = key in CONFIG
    CONFIG.pop(key, None)
    return existed


def describe_config():
    return [f"{key} = {value} ({type(value).__name__})" for key, value in CONFIG.items()]


print(get_config("host"), get_config("missing"), get_config("missing", "default"))
update_config({"debug": True, "port": 8080})
print(reset_config("debug"), reset_config("missing_key"))
print(describe_config())
