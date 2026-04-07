import heapq

# --------------------------
# 1. 罗马尼亚地图数据
# --------------------------
# 实际道路距离（邻接表）
graph = {
    'Arad': [('Zerind', 75), ('Sibiu', 140), ('Timisoara', 118)],
    'Zerind': [('Arad', 75), ('Oradea', 71)],
    'Oradea': [('Zerind', 71), ('Sibiu', 151)],
    'Timisoara': [('Arad', 118), ('Lugoj', 111)],
    'Lugoj': [('Timisoara', 111), ('Mehadia', 70)],
    'Mehadia': [('Lugoj', 70), ('Drobeta', 75)],
    'Drobeta': [('Mehadia', 75), ('Craiova', 120)],
    'Sibiu': [('Arad', 140), ('Oradea', 151), ('Fagaras', 99), ('Rimnicu Vilcea', 80)],
    'Fagaras': [('Sibiu', 99), ('Bucharest', 211)],
    'Rimnicu Vilcea': [('Sibiu', 80), ('Craiova', 146), ('Pitesti', 97)],
    'Craiova': [('Drobeta', 120), ('Rimnicu Vilcea', 146), ('Pitesti', 138)],
    'Pitesti': [('Rimnicu Vilcea', 97), ('Craiova', 138), ('Bucharest', 101)],
    'Bucharest': [('Fagaras', 211), ('Pitesti', 101), ('Giurgiu', 90), ('Urziceni', 85)],
    'Giurgiu': [('Bucharest', 90)],
    'Urziceni': [('Bucharest', 85), ('Hirsova', 98), ('Vaslui', 142)],
    'Hirsova': [('Urziceni', 98), ('Eforie', 86)],
    'Eforie': [('Hirsova', 86)],
    'Vaslui': [('Urziceni', 142), ('Iasi', 92)],
    'Iasi': [('Vaslui', 92), ('Neamt', 87)],
    'Neamt': [('Iasi', 87)]
}

# 到 Bucharest 的直线距离（启发函数 h）
heuristic = {
    'Arad': 366,
    'Zerind': 374,
    'Oradea': 380,
    'Timisoara': 329,
    'Lugoj': 244,
    'Mehadia': 241,
    'Drobeta': 242,
    'Sibiu': 253,
    'Fagaras': 176,
    'Rimnicu Vilcea': 193,
    'Craiova': 160,
    'Pitesti': 101,
    'Bucharest': 0,
    'Giurgiu': 77,
    'Urziceni': 80,
    'Hirsova': 151,
    'Eforie': 161,
    'Vaslui': 199,
    'Iasi': 226,
    'Neamt': 234
}

# --------------------------
# 2. A* 算法实现
# --------------------------
def a_star(start, goal):
    # 优先队列 (f, 当前节点, 路径, g)
    open_heap = []
    heapq.heappush(open_heap, (heuristic[start], start, [start], 0))

    closed = set()

    while open_heap:
        f, current, path, g = heapq.heappop(open_heap)

        if current == goal:
            return path, g  # 返回最优路径与总距离

        if current in closed:
            continue
        closed.add(current)

        for neighbor, cost in graph[current]:
            new_g = g + cost
            new_f = new_g + heuristic[neighbor]
            new_path = path + [neighbor]
            heapq.heappush(open_heap, (new_f, neighbor, new_path, new_g))

    return None, None

# --------------------------
# 3. 运行
# --------------------------
if __name__ == '__main__':
    start = 'Arad'
    goal = 'Bucharest'
    path, total = a_star(start, goal)

    print("最优路径：", ' → '.join(path))
    print("总距离：", total)