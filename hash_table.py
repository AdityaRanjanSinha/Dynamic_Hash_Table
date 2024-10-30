from prime_generator import get_next_size

class HashTable:
    def __init__(self, collision_type, params):
        '''
        Possible collision_type:
            "Chain"     : Use hashing with chaining
            "Linear"    : Use hashing with linear probing
            "Double"    : Use double hashing
        '''
        self.collision_type = collision_type
        self.z = params[0]
        self.old_table_size = 0
        self.table_size = params[1]
        self.size = 0
        if collision_type == "Double":
            self.z = params[0]
            self.z2 = params[1]
            self.c2=params[2]
            self.table_size=params[3]
        self.table = [None] * self.table_size

    def hashfunction(self,str1,z):
        ans=0
        for i in range(len(str1)-1,-1,-1) :
            chr=str1[i]
            curr=0
            if ord(chr)>=97 and ord(chr)<=122 :
                curr=ord(chr)-97
            else :
                curr=ord(chr)-39
            ans = ans * z + curr
        return ans


    def hash2(self,str1,z2,c2) :
        return (c2 - ((self.hashfunction(str1,z2))%c2))



    def get_slot(self, key):
        index = self.hashfunction(key , self.z)%self.table_size
        if self.collision_type == "Chain":
            return index
        elif self.collision_type == "Linear":
            start = index
            while self.table[index] is not None and self.table[index][0] != key:
                index = (index + 1) % self.table_size
                if index == start:  # Avoid infinite loop
                    break
            
        elif self.collision_type == "Double":
            start = index
            step_size = self.hash2(key , self.z2 , self.c2)%self.table_size
            while self.table[index] is not None and self.table[index][0] != key:
                index = (index + step_size) % self.table_size
                if index == start:  
                    break
        return index

    def get_load(self):
        return self.size / self.table_size

    def rehash(self):
        pass
        

    def __str__(self):
        pass

    
# IMPLEMENT ALL FUNCTIONS FOR CLASSES BELOW
# IF YOU HAVE IMPLEMENTED A FUNCTION IN HashTable ITSELF, 
# YOU WOULD NOT NEED TO WRITE IT TWICE

class HashSet(HashTable):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)

    def insert(self, key):
        slot = self.get_slot(key)
        if self.collision_type == "Chain":
            if self.table[slot] is None:
                self.table[slot] = []
            if (key,None) not in self.table[slot]:
                self.table[slot].append((key,None))
                self.size += 1
        else:
            if self.table[slot] is None:
                self.table[slot] = (key,None)
                self.size += 1


    def find(self, key):
        slot = self.get_slot(key)
        if self.collision_type == "Chain":
            if self.table[slot] is not None:
                for k in self.table[slot]:
                    if k[0] == key:
                        return True
        else:
            if self.table[slot] is not None and self.table[slot][0] == key:
                return True
        return False

    def __str__(self): 
        content = []
        for slot in self.table:
            if slot is None:
                content.append("<EMPTY>")
            elif isinstance(slot, list):
                content.append(" ; ".join(key[0] for key in slot)) 
            else:
                content.append(slot[0])  
        ans =  " | ".join(content)
        return ans

    def str1(self): 
        content = []
        for slot in self.table:
            if slot is None:
                content.append("<EMPTY>")
            elif isinstance(slot, list):
                content.append(" ; ".join(key[0] for key in slot)) 
            else:
                content.append(slot[0])  
        ans =  " | ".join(content)
        return ans


    
class HashMap(HashTable):
    def __init__(self, collision_type, params):
        super().__init__(collision_type, params)

    def insert(self, x):
        key, value = x
        slot = self.get_slot(key)
        if self.collision_type == "Chain":
            if self.table[slot] is None:
                self.table[slot] = []
            for i, (k, v) in enumerate(self.table[slot]):
                if k == key:
                    self.table[slot][i] = (key, value) 
                    return
            self.table[slot].append((key, value))  
            self.size += 1
        else:
            if self.table[slot] is None or self.table[slot][0] == key:
                self.table[slot] = (key, value)
                self.size += 1

    def find(self, key):
        slot = self.get_slot(key)
        if self.collision_type == "Chain":
            if self.table[slot] is not None:
                for k, v in self.table[slot]:
                    if k == key:
                        return v
        else:
            if self.table[slot] is not None and self.table[slot][0] == key:
                return self.table[slot][1]
        return None

    def __str__(self):
        content = []
        for slot in self.table:
            if slot is None:
                content.append("⟨EMPTY⟩")
            elif isinstance(slot, list):
                content.append(" ; ".join(f"({key}, {value})" for key, value in slot))
            else:
                content.append(f"({slot[0]}, {slot[1]})" if slot is not None else "⟨EMPTY⟩")
        ans = " | ".join(content)
        return ans


