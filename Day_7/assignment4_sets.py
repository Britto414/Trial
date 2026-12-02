PERMISSIONS = {
    "alice": {"read", "write", "delete", "admin"},
    "bob": {"read", "write"},
    "charlie": {"read"},
    "diana": {"read", "write", "delete"},
    "eve": {"read", "admin"},
}


def unique_cities(trainees):
    return sorted({t["city"] for t in trainees})


def fast_lookup(items):
    collection = set(items)

    def check(item):
        return item in collection

    return check


def safe_discard_all(s, to_remove):
    for item in to_remove:
        s.discard(item)
    return s


def users_with_permission(perm, permissions):
    return {user for user, perms in permissions.items() if perm in perms}


def users_with_all(perms, permissions):
    return {user for user, p in permissions.items() if perms <= p}


def users_with_any(perms, permissions):
    return {user for user, p in permissions.items() if perms & p}


def missing_permissions(username, required, permissions):
    if username not in permissions:
        raise KeyError(username)
    return required - permissions[username]


def can_elevate(username, permissions):
    p = permissions.get(username, set())
    return {"read", "write"} <= p and "admin" not in p


print(unique_cities([{"city": "Chennai"}, {"city": "Mumbai"}, {"city": "Chennai"}]))
checker = fast_lookup(["Alice", "Bob", "Charlie"])
print(checker("Alice"), checker("Diana"), safe_discard_all({1, 2, 3}, [2, 9]))
print(users_with_permission("admin", PERMISSIONS))
print(users_with_all({"read", "write", "delete"}, PERMISSIONS))
print(users_with_any({"admin", "delete"}, PERMISSIONS))
print(missing_permissions("bob", {"read", "write", "delete", "admin"}, PERMISSIONS))
print(
    can_elevate("bob", PERMISSIONS),
    can_elevate("alice", PERMISSIONS),
    can_elevate("charlie", PERMISSIONS),
)
