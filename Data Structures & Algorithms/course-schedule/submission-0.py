class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Map each course to its list of prerequisites
        preMap = {i: [] for i in range(numCourses)}
        
        # preMap = {}
        # for i in range(numCourses):
            # preMap[i] = []

        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        # Tracks courses along the current DFS 
        visiting = set()

        def dfs(course):
            # Cycle detected! 
            if course in visiting:
                return False
            # No prerequisites left to check (already verified safe)
            if preMap[course] == []:
                return True

            visiting.add(course)
            for prereq in preMap[course]:
                if not dfs(prereq):
                    return False
            visiting.remove(course)

            # Mark this course as completely verified so we don't re-work it
            preMap[course] = []
            return True

        # Check every course (handles disconnected graphs)

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True 