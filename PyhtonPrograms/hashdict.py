class MyHashDict:
    def __init__(self,m):
        self.m = m
        self.table = [[] for i in range(m)]
       # print(self.table)

    def division_hash(self,key):
        return key%self.m

    def insert(self,key,value):
        index = self.division_hash(key)
        bucket = self.table[index]
        for i,(k,v) in enumerate(bucket):
            if k == key:
                bucket[i]=(key,value)
                return
            
        bucket.append((key,value))

    
    def get(self,key):
        index = self.division_hash(key)
        bucket = self.table[index]
        for i,(k,v) in enumerate(bucket):
            if key == k:
                return v
            
    def remove(self,key):
        bucket=self.table[self.division_hash(key)]
        for i,(k,v) in enumerate(bucket):
            if key==k:
                del bucket[i]
                return
            
        raise KeyError(f"Key {key} not found")
        
        
        
dicthas = MyHashDict(5)

dicthas.insert(10, "apple")
dicthas.insert(15, "banana")
dicthas.insert(20, "orange")
print(dicthas.table)
print(dicthas.get(15))
dicthas.remove(15)
print(dicthas.table)




#dicthas = MyHashDict(10)
