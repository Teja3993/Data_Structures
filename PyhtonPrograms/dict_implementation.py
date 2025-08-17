class MyDictionary:
    def __init__(self, size=10):
        self.size = size
        self.table = self.create_hashtable()
    
    def hash_function(self, key):
        """Simple division method hash function"""
        return hash(key) % self.size
    
    def create_hashtable(self):
        """Initialize hash table as a list of empty lists (for chaining)"""
        return [[] for _ in range(self.size)]
    
    def insert(self, key, value):
        """Insert key-value pair into the hash table"""
        index = self.hash_function(key)
        # Check if key already exists, update value if so
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                return
        # Otherwise, insert new key-value pair
        self.table[index].append([key, value])
    
    def search(self, key):
        """Search for a key and return its value if found"""
        index = self.hash_function(key)
        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]
        return None  # not found
    
    def lookup(self, key):
        """Alias for search (like Python dict.get)"""
        return self.search(key)
    
    def delete(self, key):
        """Delete a key-value pair if it exists"""
        index = self.hash_function(key)
        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                self.table[index].pop(i)
                return True
        return False  # not found
    
    def __str__(self):
        """Pretty print the hash table"""
        return str(self.table)


# Example usage:
if __name__ == "__main__":
    d = MyDictionary(size=5)
    
    d.insert("apple", 10)
    d.insert("banana", 20)
    d.insert("orange", 30)
    
    print("Search apple:", d.search("apple"))
    print("Lookup banana:", d.lookup("banana"))
    print("Search grape (not inserted):", d.search("grape"))
    
    print("Before delete:", d)
    d.delete("banana")
    print("After delete:", d)
