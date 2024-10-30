from prime_generator import get_next_size
from hash_table import HashTable , HashSet , HashMap

class DynamicHashSet(HashSet):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)

    def insert(self, key):
        # YOU DO NOT NEED TO MODIFY THIS
        super().insert(key)
        
        if self.get_load() >= 0.5:
            self.rehash()
        
    def rehash(self):
        new_size = get_next_size()
        new_table = [None] * new_size
        old_table = self.table
        old_size = self.table_size
        self.table_size = new_size
        self.table = new_table
        self.size = 0  
        for slot in old_table:
            if slot is not None:
                if self.collision_type == "Chain":
                    for key in slot:
                        self.insert(key[0])
                else:
                    key = slot
                    self.insert(key[0])
        

        
class DynamicHashMap(HashMap):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)

    def insert(self, key):
        # YOU DO NOT NEED TO MODIFY THIS
        super().insert(key)
        
        if self.get_load() >= 0.5:
            self.rehash()
        
    def rehash(self):
        new_size = get_next_size()
        new_table = [None] * new_size
        old_table = self.table
        old_size = self.table_size
        self.table_size = new_size
        self.table = new_table
        self.size = 0  
        for slot in old_table:
            if slot is not None:
                if self.collision_type == "Chain":
                    for key, value in slot:
                        self.insert((key, value))
                else:
                    key, value = slot
                    self.insert((key, value))
