class SimpleDict:
    def __init__(self):
        self.keys = []
        self.values = []

    def insert(self, key, value):
        if key in self.keys:
            index = self.keys.index(key)
            self.values[index] = value  # update existing key
        else:
            self.keys.append(key)
            self.values.append(value)

    def lookup(self, key):
        if key in self.keys:
            index = self.keys.index(key)
            return self.values[index]
        return None

    def search(self, key):
        return key in self.keys

    def delete(self, key):
        if key in self.keys:
            index = self.keys.index(key)
            self.keys.pop(index)
            self.values.pop(index)
            return True
        return False
