class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mapping1 = {}
        mapping2 = {}

        for a, b in zip(s, t):
            if a in mapping1 and mapping1[a] != b:
                return False

            if b in mapping2 and mapping2[b] != a:
                return False

            mapping1[a] = b
            mapping2[b] = a

        return True