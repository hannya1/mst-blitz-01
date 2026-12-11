from glob import glob


def mst(data):
    numbers = list(map(int, data.split()))
    n, m = numbers[:2]
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    edges = []
    append = edges.append
    values = iter(numbers)
    next(values)
    next(values)
    for u, v, w in zip(values, values, values):
        if u != v:
            append((w << 32) | (u << 16) | v)
    if len(edges) < n - 1:
        return -1
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    remaining = n - 1
    total = 0
    for edge in edges:
        u = (edge >> 16) & 65535
        v = edge & 65535
        pu = parent[u]
        while pu != u:
            parent[u] = u = parent[pu]
            pu = parent[u]
        pv = parent[v]
        while pv != v:
            parent[v] = v = parent[pv]
            pv = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += edge >> 32
            remaining -= 1
            if remaining == 0:
                return total
    return -1


def main():
    path = glob('/input/*.in')[0]
    with open(path, 'rb') as source:
        answer = mst(source.read())
    name = path.rsplit('/', 1)[1][:-3]
    with open('/output/' + name + '.out', 'w') as target:
        target.write(str(answer) + '\n')


if __name__ == '__main__':
    main()
