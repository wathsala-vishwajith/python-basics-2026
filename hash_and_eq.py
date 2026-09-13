class User:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def __hash__(self):
        return hash((self.id))

    def __eq__(self, other):
        if isinstance(other, User):
            return self.id == other.id
        return False


a = User("Alice", 1)
b = User("Bob", 1)

print(a == b)  # True, because their ids are the same
print(hash(a) == hash(b))  # True, because their ids are the same