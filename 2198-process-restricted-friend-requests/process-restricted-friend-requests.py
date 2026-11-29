class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        for u, v in requests:
            ru, rv = find(u), find(v)

            if ru == rv:
                result.append(True)
                continue

            allowed = True

            for x, y in restrictions:
                rx, ry = find(x), find(y)

                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    allowed = False
                    break

            if allowed:
                parent[ru] = rv
                result.append(True)
            else:
                result.append(False)

        return result