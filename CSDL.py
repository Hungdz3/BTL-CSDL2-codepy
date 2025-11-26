import heapq
graph = {
    "Phú Thượng": {"Nhật Tân" : 3000, "Xuân La" : 3400},
    "Xuân La": {"Phú Thượng" : 3400, "Bưởi" : 2300, "Quảng An" : 7400},
    "Bưởi": {"Xuân La" : 2300, "Thụy Khuê" : 1700, "Quảng An" : 5100},
    "Nhật Tân": {"Phú Thượng" : 3000, "Quảng An" : 2400, "Tứ Liên" : 1800},
    "Quảng An": {"Bưởi" : 5100, "Nhật Tân" : 2400, "Thụy Khuê" : 5300, "Tứ Liên" : 2600, "Xuân La" : 7400},
    "Thụy Khuê": {"Bưởi" : 1700, "Quảng An" : 5300, "Yên Phụ" : 3400},
    "Tứ Liên": {"Nhật Tân" : 1800, "Quảng An" : 2600, "Yên Phụ" : 2500},
    "Yên Phụ": {"Thụy Khuê" : 3400, "Tứ Liên" : 2500}
}

def dijkstra(graph, start, goal):
    pq = [(0, start, None)]
    dist = {start: 0}
    parent = {start: None}
    visited = set()
    while pq:
        d, u, p = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        parent[u] = p
        if u == goal:
            break
        for v, w in graph.get(u, {}).items():
            nd = d + w
            if v not in dist or nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v, u))
    if goal not in dist:
        return None, None

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()
    return dist[goal], path

if __name__ == "__main__":
    start = "Tứ Liên"
    goal = "Phú Thượng"
    cost, path = dijkstra(graph, start, goal)
    if path:
        print("Chi phí:", cost)
        print("Đường đi:", " -> ".join(path))
    else:
        print("Không tìm thấy đường đi.")