number_cities = int(input("Введите кол-во населенных пунктов: "))
number_roads = int(input("Введите кол-во дорог: "))
graph = {}

for road in range(number_roads):
    line = input("Введите названия населенных пунктов и расстояние "
                 "между ними(через пробел): ").lower().split()
    city1, city2, distance = line[0], line[1], int(line[2])
    if city1 not in graph: graph[city1] = {}
    if city2 not in graph: graph[city2] = {}
    graph[city1][city2] = distance
    graph[city2][city1] = distance

start, end = input("Введите населенные пункты для поиска "
                   "расстояния(через пробел): ").lower().split()

def find_min_path(current_city, target_city, visited, current_dist):
    if current_city == target_city:
        return current_dist

    min_length = 1000000
    visited.add(current_city)

    for neighbor, way in graph[current_city].items():
        if neighbor not in visited:
            length = find_min_path(neighbor, target_city, visited.copy(), current_dist + way)
            min_length = min(min_length, length)

    return min_length

result = find_min_path(start, end, set(), 0)
print(result)
