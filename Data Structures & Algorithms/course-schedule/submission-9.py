class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        unlocks = defaultdict(list)
        pre_count = [0] * (numCourses + 1)
        for course, pre in prerequisites:
            unlocks[pre].append(course)
            pre_count[course] += 1
        queue = collections.deque()
        for i in range(numCourses):
            if pre_count[i] == 0:
                queue.append(i)
        
        while queue:
            for _ in range(len(queue)):
                pre = queue.popleft()
                for course in unlocks[pre]:
                    pre_count[course] -= 1
                    if pre_count[course] == 0:
                        queue.append(course)
        return pre_count == [0] * (numCourses + 1)


        