class ListNode:

    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.next = None
        self.prev = None



class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.right = ListNode(0, 0)
        self.left = ListNode(0, 0)
        self.right.prev = self.left
        self.left.next = self.right
        self.cache = {}

    def insert(self, node):
        end = self.right.prev
        end.next = node
        node.prev = end
        node.next = self.right
        self.right.prev = node

    def remove(self, node):
        prv = node.prev
        nxt = node.next
        prv.next = nxt
        nxt.prev = prv
        
    def get(self, key: int) -> int:
        if key not in self.cache:
            return - 1
        res = self.cache[key]
        self.remove(res)
        self.insert(res)
        return res.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = ListNode(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]


        
