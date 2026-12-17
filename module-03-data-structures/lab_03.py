"""Lab 3: Contact book with search."""
contacts = [
    {"name": "Ada", "email": "ada@example.com"},
    {"name": "Grace", "email": "grace@example.com"},
]
def find(name):
    for c in contacts:
        if c["name"].lower() == name.lower():
            return c
    return None
print(find("ada"))
contacts.append({"name": "Linus", "email": "linus@example.com"})
print(f"{len(contacts)} contacts")
