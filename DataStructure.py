class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next_node = None
    
    def get_key(self):
        return self.key
    
    def get_value(self):
        return self.value
    
    def set_value(self, value):
        self.value = value
    
    def get_next_node(self):
        return self.next_node
    
    def set_next_node(self, next_node):
        self.next_node = next_node


class Linkedlist:
    def __init__(self, head_node = None):
        self.head_node = head_node
    
    def insert(self, key, value):
        print(f"Start insert of {value}")
        game_node = Node(key, value)
        current_node = self.head_node
        
        if not current_node:
            self.head_node = game_node
            
        while current_node:
            next_node = current_node.get_next_node()
            if not next_node:
                print(f"Inserted value")
                current_node.set_next_node(game_node)
            current_node = next_node
    
    def remove_node(self, node):
        current_node = self.head_node
        
        if not current_node:
            return
        
        if current_node == node:
            self.head_node = current_node.get_next_node()
            return
            
        while current_node.get_next_node():
            next_node = current_node.get_next_node()
            
            if next_node == node:
                current_node.set_next_node(next_node.get_next_node())
                return
            
            current_node = next_node
    
    def __iter__(self):
        current_node = self.head_node
        while current_node:
            yield current_node
            current_node = current_node.get_next_node()


class Hashmaps:
    def __init__(self, size):
        self.array_size = size
        self.array = [Linkedlist() for i in range(size)]
    
    def hash(self, key):
        encoded_key = key.encode()
        hash_key = sum(encoded_key)
        return hash_key
    
    def compress(self, hashed_key):
        return hashed_key % self.array_size
    
    def assign(self, key, value):
        array_index = self.compress(self.hash(key))
        
        linked_list_in_array = self.array[array_index]
        print(f"Inserting value into linked list @ index: {array_index} for {key}")
        linked_list_in_array.insert(key, value)
    
    def retrieve(self, key):
        key = key.title()
        print("Searching for: ", key)
        array_index = self.compress(self.hash(key))
        linked_list_in_array = self.array[array_index]
        
        for current_node in linked_list_in_array:
            print("current_node: ", current_node.get_key())
            if current_node.get_key().lower() == key.lower():
                return current_node
    
    def remove(self, key):
        array_index = self.compress(self.hash(key))
        linked_list_in_array = self.array[array_index]
        
        for current_node in linked_list_in_array:
            if current_node.get_key().lower() == key.lower():
                return linked_list_in_array.remove_node(current_node)