class ListNode:
    
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity
        self.left = ListNode(0, 0)
        self.right = ListNode(0, 0)
        self.right.prev = self.left
        self.left.next = self.right

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        res = self.cache[key]
        self.delete(res)
        self.insert(res)
        return res.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.delete(self.cache[key])
        self.cache[key] = ListNode(key, value)
        self.insert(self.cache[key])
        if len(self.cache) > self.cap:
            lru = self.left.next 
            self.delete(lru)
            del self.cache[lru.key]
            
        
        
        
    
    def insert(self, node):
        end = self.right.prev
        end.next = node
        node.prev = end
        node.next = self.right
        self.right.prev = node
        


    def delete(self, node):
        nxt = node.next
        prev = node.prev
        prev.next = nxt
        nxt.prev = prev
        
