# Hash maps w/ separate chaining collision handling

class HashMap:
    def __init__(self,size):
        self.size = size
        self.hash_map = [[] for _ in range(size)] #Separate Chaining Collision Handling
    
    #insert/update method
    def insert(self, key, value):
        hashed_key = hash(key) % self.size #hash is a bulit in python function for creating a hash value
        bucket = self.hash_map[hashed_key]

        for index, (record_key, record_value) in enumerate(bucket):
            if(key == record_key):
                bucket[index] = (key,value)
                return
        bucket.append((key,value))
    
    # delete method
    def delete(self, key):
        hashed_key = hash(key) % self.size
        bucket = self.hash_map[hashed_key]

        for index, (record_key, record_value) in enumerate(bucket):
            if key == record_key:
                bucket.pop(index)
                return
        return("Value not found.")
    
    # retrieve method 
    def retrieve(self, key):
        hashed_key = hash(key) % self.size
        bucket = self.hash_map[hashed_key]

        for index, (record_key, record_value) in enumerate(bucket): #nested tuple unpacking
            if key == record_key:
                return record_value
        return "Key not found."

    def __str__(self):
        return str((self.hash_map))
    

#Tests

yc = HashMap(4)
yc.insert('Jared', 'Partner')
yc.insert('Ryan', 'Operations')
yc.insert('Gary', "President")
print(yc)
