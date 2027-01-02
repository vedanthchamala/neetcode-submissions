class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        pre_count = [0] * (numCourses + 1)
        mp = defaultdict(list)

        for course, pre in prerequisites:
            mp[pre].append(course)
            pre_count[course] += 1
        q = collections.deque()
        
        for i in range(numCourses):
            if pre_count[i] == 0:
                q.append(i)
                res.append(i)
        while q:
            for _ in range(len(q)):
                cur = q.popleft()
                for course in mp[cur]:
                    pre_count[course] -= 1
                    if pre_count[course] == 0:
                        q.append(course)
                        res.append(course)
        if pre_count == [0] * (numCourses + 1):
            return res
        else:
            return []
        