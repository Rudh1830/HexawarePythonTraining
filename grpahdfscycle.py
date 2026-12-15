
# ============================================================
# PROBLEM 3: GRAPH - DFS CYCLE DETECTION
# ============================================================


def has_cycle(graph):
    state = {course: 0 for course in graph}

    def dfs(course):
        if state[course] == 1:
            return True
        if state[course] == 2:
            return False

        state[course] = 1
        for neighbour in graph[course]:
            if dfs(neighbour):
                return True
        state[course] = 2
        return False

    for course in graph:
        if dfs(course):
            return True
    return False


if __name__ == "__main__":
    print("\nPROBLEM 3: GRAPH CYCLE DETECTION")
    cyclic_graph = {
        "Python": ["FastAPI"],
        "FastAPI": ["Full Stack"],
        "Full Stack": ["Python"]
    }
    print("Circular prerequisite:", has_cycle(cyclic_graph))