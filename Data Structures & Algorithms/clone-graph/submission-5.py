"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        mp = {node: Node(node.val)}
        queue = collections.deque()
        queue.append(node)

        while queue:
            cur = queue.popleft()
            for adj in cur.neighbors:
                if adj not in mp:
                    mp[adj] = Node(adj.val)
                    queue.append(adj)
                mp[cur].neighbors.append(mp[adj])
        return mp[node]
            
                
                

                






        