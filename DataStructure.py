"""Data structures used by the recommender.

This module provides a minimal linked list Node, a Linkedlist container, and a
Hashmaps class used as a simple hashmap implementation for storing game data.
"""


class Node:
    """A node holding a key and value for linked lists.

    Args:
        key (str): The node key.
        value (Any): The stored value.
    """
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
        game_node = Node(key, value)
        current_node = self.head_node
        
        if not current_node:
            self.head_node = game_node
            return
            
        while current_node:
            if current_node.get_key() == key:
                current_node.set_value(value)
                return
            next_node = current_node.get_next_node()
            if not next_node:
                current_node.set_next_node(game_node)
                return
            current_node = next_node
    
    def remove_node(self, key):
        current_node = self.head_node
        
        if not current_node:
            return
        
        if current_node.get_key() == key:
            self.head_node = current_node.get_next_node()
            return
            
        while current_node.get_next_node():
            next_node = current_node.get_next_node()
            
            if next_node.get_key() == key:
                current_node.set_next_node(next_node.get_next_node())
                return
            
            current_node = next_node
    
    def __iter__(self):
        current_node = self.head_node
        while current_node:
            yield current_node
            current_node = current_node.get_next_node()


class Hashmaps:
    """Simple hashmap using separate chaining (Linkedlist) and case-insensitive keys (title-cased)."""
    def __init__(self, size):
        self.array_size = size
        self.array = [Linkedlist() for i in range(size)]

    def hash(self, key):
        """Return an integer hash for the given key."""
        encoded_key = key.encode()
        hash_key = sum(encoded_key)
        return hash_key

    def compress(self, hashed_key):
        """Compress the hashed key into an array index."""
        return hashed_key % self.array_size

    def assign(self, key, value):
        """Store the value under key (keys are stored title-cased)."""
        key = key.title()

        array_index = self.compress(self.hash(key))

        linked_list_in_array = self.array[array_index]
        linked_list_in_array.insert(key, value)

    def retrieve(self, key):
        """Retrieve the value for key or return None if not found."""
        key = key.title()
        array_index = self.compress(self.hash(key))
        linked_list_in_array = self.array[array_index]
        for current_node in linked_list_in_array:
            if current_node.get_key().title() != key:
                continue
            elif current_node.get_key().title() == key:
                return current_node.get_value()
        return None

    def remove(self, key):
        """Remove the first node with matching key from the hashmap."""
        key = key.title()
        array_index = self.compress(self.hash(key))
        linked_list_in_array = self.array[array_index]

        for current_node in linked_list_in_array:
            if current_node.get_key() == key:
                return linked_list_in_array.remove_node(key)
