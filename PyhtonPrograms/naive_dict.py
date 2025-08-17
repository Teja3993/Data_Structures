class Mydict:
    def __init__(self,list_of_tuples):
        self.list_of_tuples=list_of_tuples

    def insert(self,key,value):
        present=False
        for i,(k,v) in enumerate(self.list_of_tuples):
            if k==key:
                present = True
                self.list_of_tuples[i]=(key,value)
                break
            
            
        if present == False:
            self.list_of_tuples.append((key,value))

    def get(self,key):
        for i,(k,v) in enumerate(self.list_of_tuples):
            if k==key:
                return v
            
            
    def remove(self,key):
        for i,(k,v) in enumerate(self.list_of_tuples):
            if k==key:
                del self.list_of_tuples[i]
                return
            
    def __str__(self):
        return ','.join(f"{k}:{v}" for k,v in self.list_of_tuples)
    

students = [
    (101, "Alice"),
    (102, "Bob"),
    (103, "Charlie"),
    (104, "Diana")
]

dict1 = Mydict(students)
dict1.insert(102,"Abhi")
print(dict1.__str__())
print(dict1.get(104))
print(dict1.get(105))
dict1.remove(101)
print(dict1.__str__())





